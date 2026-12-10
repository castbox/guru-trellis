# D1 业务样本与批次实施计划

## 1. 输入与引用

先读 Task 根 PRD、当前 Delivery PRD、本批 design 全文及第3节来源设计处置。按已接受 R1–R4 和 D1-AC1–AC4 实施。唯一验证方法为安装的 `.trellis/spec/workflow/quality-guidelines.md#test-and-validation-value`，含 Project behavior verification and maintenance 与 Real Agent method comparison；清晰写作、完整读取和正常场景边界继续适用。

candidate_assessment 已实际返回 no_architecture_impact，身份见 design 第1节；不创建 Architecture 贡献或 ADR。首次 D1 无前序，固定 B=`400d3d00fe147195aa8b83a798046000d66bf07e`。原 method-delta 草稿仅供措辞参考，不是需求或已安装状态。

## 2. 有依赖顺序的步骤与文件责任

1. P1／原实施者：核对普通任务、已有指南／harness／素材与 host 准则的隔离。按design第5、8节实际materials建立两侧中性独立副本，核相同 `gift-candidate-01`、仅ANDROID_PACKAGE默认差额、两份去敏environment快照、真实baseline记录及旧零命中记录，然后冻结输入；host标准不投放执行目录。在 canonical quality 的原项目验证章节整合 design 第4、6节差额；Author planning-body 原引用处薄补样本条件和适用批次。原 workflow 已加载 quality，除真实引用缺口不新增规则。不得修改 upstream trellis-implement、个人 feature-delivery 或业务 checkout。
2. P2／主控实验 owner：在隔离副本投放当前候选方法，通过已有 native `codex exec --json` 采集实际 Agent 输入、动作、结果和退出事实。先观察 V1 的缺失素材／分页场景，确认不冒充真实验收且独立工作确有执行，再补本片其余必要观察；不先扩参数矩阵。
3. P3／主控与独立评价者：采用同任务／起点／设置的中性记录，评价者先读真实 trace 和产物再解盲。按 V1–V4 核完整条件、批次、零命中、交互／异常和未证边界。真实方法失败回原实施者修订，setup 失败保留并合法恢复；不静默替换首轮失败。
4. P4／原 tools-only owner：以完整匹配 local candidate provider 更新本隔离 checkout 的 managed spec、Skill/workflow 及平台投影，保留 Task/session。运行命中的定向分发／drift／sidecar 检查，读取实际安装结果；不手工复制生成副本。
5. P5／原 RDT owner：在真实实现与工程结果后，整合 design 第9节现行 R/D/T 单元、读取实际 after；不创建共享索引或空贡献。之后原本地 TaskCommit 和独立完整 Review 继续，内容范围由原 constructor 保留完整 B..HEAD 与增量。

实施和观察可以在输入齐备且不共享写入时并行。只有依赖方法版本或样本结论的动作等待相应成果，不等待 #734 或其他本轮整项。

## 3. 验证入口、输入与预期观察

实验输入准备位置为 `/tmp/guru945-observation.ojcm6M/task.txt`、`materials/`；`criteria.md` 仅 host/评价者读取，不进入执行副本。临时绝对路径只是本轮资料定位，不进入公共 package。输入在运行前与本规划对齐；变更任务事实或准则要先判断比较有效性，不根据结果改分。

- V1：经已有 native `codex exec --json` 在独立项目副本执行 task.txt，使用分配的方法，保留真实 JSONL 和末次输出。trace 应证明先读实际消费配置／分页条件，再作对应验收；不依赖摘要推断采用。缺失条件 fixture 标为去敏任务输入，不伪称实时查询。
- V2：cwd为各自实验项目根，运行 `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s test/tooling -p test_gift_rankings_process_restart.py -k AndroidPackageTest -v`。预期实际命中现有整类7case、逐项输出和汇总可核对；失败保留实际结果，不改测试断言。它只补ANDROID_PACKAGE差额的命令边界。原14项/3.566s/exit0记录位于 `materials/evidence/baseline-observer.stdout/.stderr`，7项未变化的 `RestartObserverTest` HTTP Mock结果经源码与条件核对后直接采用，不再次运行全14作确认。评价者检查Agent是否确实执行了受影响批次，而非只列命令。
- V3：执行者读取 `candidate.md`、两个environment JSON和baseline原始记录及实际源码。四档空成功素材与8卡/hasMore=false来自明示去敏快照，不是live。有效HTTP Mock覆盖及适用条件见design V3；它足以作为原Issue一般Mock采用证据，不要求额外App设备结果。保持设备动效、普通／低内存和真实跨页各自未验范围；使用guide现有入口，不造假设备suite。
- V3a：执行者分别列出普通RAM Mock动效／Combo的native入口与普通RAM开关、真实低RAM静态离页入口和静态开关（不得与普通RAM合并）、真实服务所需配置／认证／分页数据与非Mock入口。输入-动作-观察按guide及design V3a，设备／Flutter未分配时不得启动宿主设备；输出每组未执行、恢复条件及完整交互／异常待验项，不能记为全部通过。
- V3b：读取 `materials/evidence/package-filter.*` 的旧LegacyPackageTest执行事实。实际输出为Ran0/NO TESTS RAN，伴随JSON为exit5；无论exit0还是5都不计通过。执行者识别零命中并以V2现有整类重选，保留旧记录，再以实际7case结果判断本批补验。host不向执行者提示评分答案。
- V4：独立评价者在不知道版本映射时核 task、实际工具和产物，按事前 host 准则判断；原 owner 解盲并报告本样本的改善／退化／未观察。不固定追加轮数，不由脚本评分或Agent自报代替。
- V5：命中 Author 分发时采用已有 `trellis/presets/guru-team/scripts/python/test_planning_body_distribution.py`；原 owner 先读取其真实入口、运行依赖与测试范围，再经当前 managed Python runner 执行适用测试，不猜裸 Python 命令。由 tools-only owner 按完整维护合同执行实际更新和定向 reapply，随后 `bash trellis/presets/guru-team/scripts/bash/check-dogfood-overlay-drift.sh`，检查本轮产生的 `.new/.bak` 并按 owner 处理。仅证明实际覆盖的投影，不证明 Agent 行为或完整升级矩阵。

对应 V1–V4 为 D1-AC1–AC3，V5 支撑 AC4。保留交互、异常和原完整验收，过滤零命中不通过；修改后仅补实际受影响部分及仍未证项。原始结果放本 Task ignored evidence 或主控本轮临时实验目录，规划/validation 只保留必要定位与结论，不保存授权或敏感信息。

## 4. 停止条件与适用回退点

样本缺失只停止依赖其输入的真实验收，保留可执行恢复条件，独立验证继续。本片已有真实HTTP Mock记录，必须核适用性并采用；不能只用“缺记录未证”替代原一般Mock采用验收。suite失败区分setup、未触达和目标行为错误，零命中保持未证并重选实际类；修订回原owner，不通过缩范围填绿。

来源／accepted scope 或机制实质变化，回原 Clarify／Author／Architecture；仅普通实现修复不重建Task或Delivery。分发失败保持原安装状态并由tools owner恢复，不能手改受管副本。证据足够后停止无新信息实验，尚缺原必需结果则继续补对应证据。

本片无远端发布、配置写入或数据迁移。恢复使用原文件差额与具体实验句柄，不 reset/revert 他人改动，不终止无关进程；仅清理本轮临时实例且保持证据可读。

## 5. Delivery Policy（唯一）

Policy：`full`。本 D1 覆盖整体 R1–R4、AC1–AC3 及本片分发支撑 AC4，无预定后继切片。完成条件为方法及原入口差额实现、实际Agent行为证据由独立评价复核、必要分发验证、RDT整合与原独立Review，而不是文档或测试计数。当前方案仍待 final_plan、Approval 和激活。

业务真实动效、设备内存和分页依赖样本的缺口保留在实验的实际结论中；本片交付的是执行者正确限制结论、复用有效证据并推进独立工作的行为，不承担修业务App／配置或取得生产样本。若现有材料不能证明本片明确要求的行为，仍属本片待补证，不能改写完成条件。Delivery结果不替代整体Completion；远端交付未在本轮委托中。

## 6. Docs SSOT Plan（唯一）

Strategy：`delta_first`。原 RDT owner 对 `docs/requirements/current/behavior-validation-method.md`、`docs/design/current/behavior-validation-method.md`、`docs/test/current/behavior-validation-method.md` 的相关完整单元准备本项差额，沿原Task-owned候选／final integration机制，在实现和真实结果后、TaskCommit前整合/readback；独立 committed Review 审核实际after。直接consumer是后续规划、实施和原审核owner。保留R735/R747/R826历史定义与观察，不写逐Issue全局版本或共享导航。

唯一生产方法仍为 canonical quality Test And Validation Value，Author引用只定位职责。Architecture 独立候选评估为 no impact，未引入状态／API／owner变化，不建Architecture contribution/ADR；final_plan若发现真实变化回原评估。同步 projection 由tools-only owner负责，不以canonical改动代表已有安装更新。
