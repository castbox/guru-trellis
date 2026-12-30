"""Measure one real create_task against a disposable, shared Git task tree."""
import argparse
import atexit
from collections import Counter
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import time


def observe():
    """Observe both the dispatcher and any original task.py create child."""
    trace = Path(os.environ["GIT_TRACE2_EVENT"])
    child = Path(sys.argv[0]).name == "task.py" and sys.argv[1:2] == ["create"]
    stage = "write" if child else "preflight"
    marks = {}
    parses = Counter()
    loads = json.loads

    def decode(*args, **kwargs):
        value = loads(*args, **kwargs)
        if isinstance(value, dict) and str(value.get("id", "")).startswith("shared-"):
            caller = sys._getframe(1).f_code
            parses[stage, Path(caller.co_filename).name, caller.co_name] += 1
        return value

    def mark(name):
        nonlocal stage
        stage = name
        marks[name] = [time.perf_counter(), trace.stat().st_size]

    def finish():
        rows = [[*key, n] for key, n in parses.items()]
        data = {"writer_child": child, "marks": marks, "parses": rows}
        trace.with_name(f"observer-{os.getpid()}.json").write_text(json.dumps(data))

    json.loads = decode
    atexit.register(finish)
    if child:
        return

    from runtime.task_lifecycle import checkout_acquisition
    acquire = checkout_acquisition.acquire_checkout

    def timed_acquire(plan, *, post_acquire):
        def timed_write(result):
            mark("write")
            post_acquire(result)
            mark("finish")

        mark("acquire")
        return acquire(plan, post_acquire=timed_write)

    checkout_acquisition.acquire_checkout = timed_acquire


def prepare(case, fixture):
    root = case.primary
    target = root.parent / "created"
    tasks = root / ".trellis/tasks"
    for index in range(500):
        name = f"shared-{index:04}"
        directory = tasks / f"10-12-{name}"
        directory.mkdir(parents=True)
        data = fixture.public_task({"id": name, "name": name})
        (directory / "task.json").write_text(json.dumps(data, indent=2) + "\n")

    def git(*args, stdin=None):
        return subprocess.run(["git", *args], cwd=root, input=stdin, check=True,
                              text=True, stdout=subprocess.PIPE).stdout.strip()

    git("add", ".trellis/tasks")
    git("commit", "-qm", "Shared task records")
    head = git("rev-parse", "HEAD")
    case.git("merge", "--ff-only", "main")
    refs = [f"refs/heads/sample-{i}" for i in range(1248)]
    refs.extend(f"refs/remotes/origin/sample-{i}" for i in range(1250))
    git("update-ref", "--stdin", stdin="".join(f"create {ref} {head}\n" for ref in refs))
    for index in range(348):
        git("worktree", "add", "-q", str(root.parent / f"tree-{index}"), f"sample-{index}")

    case.payload["creation"]["reviewed_base_source"]["commit"] = head
    case.payload["acquisition"] = {
        "route": "provision_linked_worktree", "branch_ref": "codex/created",
        "provision_disposition": "new_branch", "checkout_root": str(target),
        "decision_head": head, "transaction_id": "acquisition:linked",
        "result_id": "checkout:linked",
    }
    sample = {
        "worktrees": git("worktree", "list", "--porcelain").count("worktree "),
        "refs": len(git("for-each-ref", "--format=%(refname)", "refs/heads", "refs/remotes").splitlines()),
        "tasks": len(list(tasks.glob("*/task.json"))),
        "task_tree": git("rev-parse", "HEAD:.trellis/tasks"),
    }
    return sample, target


def report(trace, start, end):
    records = [json.loads(p.read_text()) for p in trace.parent.glob("observer-*.json")]
    parent, = [row for row in records if not row["writer_child"]]
    marks = parent["marks"]
    stages = ["preflight", "acquire", "write", "finish", "total"]
    marks.update(preflight=[start, 0], total=[end, trace.stat().st_size])
    summary = {}
    with trace.open("rb") as events:
        for stage, following in zip(stages, stages[1:]):
            begin, offset = marks[stage]
            stop, limit = marks[following]
            events.seek(offset)
            git = Counter()
            while events.tell() < limit:
                event = json.loads(events.readline())
                if event["event"] == "start":
                    git["processes"] += 1
                    for cmd in ("ls-files", "status", "ls-tree", "for-each-ref", "cat-file"):
                        if cmd in event["argv"]:
                            git[cmd] += 1
            parsed = Counter()
            for row in records:
                for phase, file, name, count in row["parses"]:
                    if phase == stage:
                        parsed[f"{file}:{name}"] += count
            summary[stage] = {"seconds": stop - begin, "git": git, "shared_json_decodes": parsed}
    summary["total"] = {
        "seconds": end - start,
        "git_processes": sum(item["git"]["processes"] for item in summary.values()),
        "writer_children": sum(row["writer_child"] for row in records),
    }
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--fork", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    skills = args.source.resolve() / "trellis/skills/guru-team"
    package = skills / "packages/guru-create-task"
    output = args.output.resolve()
    output.mkdir(parents=True)
    for key in list(os.environ):
        if key.startswith((
            "GIT_", "GURU_", "TRELLIS_", "CLAUDE_", "CURSOR_", "CODEX_", "ANTIGRAVITY_", "DSH_",
            "SNOW_", "GEMINI_", "QODER_", "KIRO_", "COPILOT_", "FACTORY_", "DROID_", "CODEBUDDY_",
        )):
            del os.environ[key]
    os.environ.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
                      TRELLIS_FIXED_FORK_SOURCE=str(args.fork.resolve()),
                      TRELLIS_CONTEXT_ID="creation-benchmark")
    spec = importlib.util.spec_from_file_location("creation_fixture", package / "tests/test_contract.py")
    fixture = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fixture)
    case = fixture.CreateTaskTests()
    try:
        case.setUp()
        sample, target = prepare(case, fixture)
        print(json.dumps(sample), flush=True)
        probe = case.primary.parent / "probe"
        probe.mkdir()
        (probe / "sitecustomize.py").symlink_to(Path(__file__).resolve())
        trace = output / "trace.jsonl"
        trace.touch()
        env = dict(os.environ, PYTHONPATH=os.pathsep.join(map(str, (probe, skills))),
                   PYTHONDONTWRITEBYTECODE="1", GIT_TRACE2_EVENT=str(trace))
        command = [sys.executable, "-m", "runtime.command", str(package),
                   "invoke-guru-create-task", "--root", str(case.primary), "--input", "-"]
        request = json.dumps(case.payload)
        (output / "input.json").write_text(request)
        start = time.perf_counter()
        result = subprocess.run(command, input=request, cwd=case.primary, env=env,
                                text=True, capture_output=True)
        end = time.perf_counter()
        (output / "stdout.json").write_text(result.stdout)
        (output / "stderr.log").write_text(result.stderr)
        if result.returncode or json.loads(result.stdout)["exit_id"] != "created":
            raise RuntimeError(result.stdout + result.stderr)
        created = target / case.ref
        if (json.loads((created / "task.json").read_text())["id"] != case.payload["creation"]["task_id"]
                or not (created / "prd.md").is_file()):
            raise RuntimeError("Missing created Task or PRD")
        summary = {"sample": sample, "python": sys.version,
                   "git": case.git("--version"), "stages": report(trace, start, end)}
        (output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    finally:
        case.doCleanups()
    print((output / "summary.json").read_text())


if __name__ == "sitecustomize":
    observe()
elif __name__ == "__main__":
    main()
