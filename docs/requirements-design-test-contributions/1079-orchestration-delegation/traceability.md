# 编排规则的替换范围

本目录给出三个目标文件的完整拟写。链接和 current 状态仅在目标位置生效。保留 RDT-REQ-ISSUE-ORCHESTRATION、RDT-DES-ISSUE-ORCHESTRATION、RDT-TST-ISSUE-ORCHESTRATION 及历史场景标识。按 ARCH-DOM-DAG-LOCAL-DISPOSITIONS 和 ADR-DAG-LOCAL-DISPOSITIONS 对齐下列关系。

|要求|设计|验证|
|---|---|---|
|R731-01、R965-01 正式处理与增量派发|D731-01、D965-01|T731-01、T965、T932|
|R932-01、R1057-01 单次预览、公开整合与退稿返工|D932-01、D1057-01|T932、T1057-01|
|R883-01 双包同步、按入口刷新和 DAG 限定清理|D883-01|T883-01 至 T883-04|
|R1057-02 合并、后继切片再停审及收尾|D1057-02|T1057-02|

R761 的图与串行调度、R917 的同步条件和既有完成证明继续生效。旧执行范围仅查 manifest.yaml 所指的历史 Git 版本。
