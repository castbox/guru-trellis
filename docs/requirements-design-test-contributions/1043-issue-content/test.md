## T1043-01 / SC1043-ISSUE：入口、分发与内容判断

对应 [R1043-01](../../requirements/current/issue-content.md) 和 [D1043-01](../../design/current/issue-content.md)。用 test_no_task_breadcrumb.py 观察四平台 SessionStart 及 Claude、Codex、Antigravity 每轮注入的读写路由与加载顺序。用 test_issue_content_distribution.py 检查真实安装和重应用后的正文、审核与规划引用、用户文件和冲突副本。

内容走读时，以已知函数、行号、枚举值及空值分支的缺陷为输入。建单须能还原因果和单测，集群建索引仅留末尾备忘。只读复审无问题时不改写。直接修改纠正错误字面值，规划不执行备忘。另核短单裁剪和明确联合交付，防止误删原承诺。注入、分发和走读不能证明每个模型都按要求操作。
