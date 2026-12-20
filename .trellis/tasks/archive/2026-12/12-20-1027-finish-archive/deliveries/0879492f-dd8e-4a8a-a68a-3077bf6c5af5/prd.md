# 归档发布校验顺序修订

## 1. 整体来源与术语
|来源|章节及角色|用途|
|---|---|---|
|[任务 PRD](../../prd.md)|R3、AC02，已接受整体范围|当前目录对应本批 planning_root，只选 AC02|
|[#1027](https://github.com/castbox/guru-trellis/issues/1027)|行为要求 3 及职责边界，要求与设计约束|发布前阻断|
|[初次提交](https://github.com/castbox/guru-trellis/commit/a602782184a351b41f47c1e34d4d05bfa846738e)|Finish invoke.py 的先行检查，P2 复核对象|定位错误优先级|

## 2. 整体与本批目标、非目标
修复先行缺件诊断掩盖原阶段错误的问题。保持 AC01 的手动处置与 AC03 的共享续办不变，不修改身份解析器或接口。

## 3. 本批起点、前序结果、依赖与剩余责任
[首轮交付](https://github.com/castbox/guru-trellis/pull/1028) 已合并并由 #1029 正式归档。现有缺件判断过早。修复后仍由 Completion 结合前序结果核验整体范围，无另一个待开发切片。

## 4. 本批调用方、场景与流程
S1 收尾人员选错月份目录、目标已存在或 Closure 漂移，收到对应原错误或刷新出口。
S2 正式投影后续跑，待发布目录缺件时得知具体文件，完整时继续原流程。

## 5. 完整行为、条件与约束
S1 保留身份、事务、Closure、载荷、路径及活动目录投影的原顺序。S2 要求 task.json 与 finish-summary.json 均为非符号链接的常规文件。缺 task.json 无法识别身份时只在任务不存在且成功路径具备有效归档定位时提示缺件。其他错误原样保留，不补写文件。设计处置见 design.md 第3节。

## 6. 本批验收、验证方式与未决项
AC02 通过 Finish 入口核对 S1 的原错误、S2 的缺件列表与零发布，以及完整归档的目标回读。无未决项。

## 7. Canonical 引用与本轮差额
docs/{requirements,design,test}/current/completion-closure.md 的 R1027、D1027、T1027 已要求发布前校验，本次恢复实现与既有要求的一致性。docs/architecture/03-domains/ownership.md 的 ARCH-DOM-028、054、060 责任不变。
