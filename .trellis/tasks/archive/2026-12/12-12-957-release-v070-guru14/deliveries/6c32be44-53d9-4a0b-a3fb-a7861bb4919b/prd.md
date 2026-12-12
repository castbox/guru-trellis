# .14 升级入口版本同步需求

## 1. 整体来源与术语

[整体需求](../../prd.md) 的 R2、AC-2 要求从真实已交付的 .14 干净源码执行 source_locked 狗粮采用。[Issue #957](https://github.com/castbox/guru-trellis/issues/957) 定义 release 版本和顺序。[PR #958](https://github.com/castbox/guru-trellis/pull/958) 已交付 .14 canonical manifest。

## 2. 整体与本批目标、非目标

本批纠正升级入口与 .14 canonical 版本不一致。交付后，后继批次从已合入的干净源码执行实际采用。

## 3. 本批起点、前序结果、依赖与剩余责任

#958 已合入 `c4bd1ec7691caf7f0ea99bd58b9dd013958d7ec6`。对该干净源码执行原 tools preview 时，入口因 `TARGET_GURU` 仍为 `.13` 拒绝加载 `.14`。依照发版合同，先交付遗漏的源码版本配对，再采用实际安装。

## 4. 本批调用方、场景与流程

发版维护者选择已合入的 .14 来源。Tools preview 读取正式来源中的 canonical 版本，进入版本匹配、Fork 锁及目标检查。完整安装入口在原升级流程中使用相同的目标版本和成功输出。

## 5. 完整行为、条件与约束

- 同步现有升级 runtime 目标字面值、成功输出 schema、consumer schema 和当前示例至 `.14`。
- 保持已有 source_locked 匹配条件和两个 owner 的入口职责。原历史安装来源按各自已发布版本使用。

## 6. 本批验收、验证方式与未决项

从有真实固定 .14 版本的干净本地候选调用原 source_locked preview，确认已越过先前版本拒绝并核对目标预览。执行受影响公开 schema 和投影验证。实际安装采用必须消费后续可核对的合入来源。本批没有未决业务选择。

## 7. Canonical 引用与本轮差额

沿 [分发架构](../../../../../docs/architecture/04-integrations/distribution.md) ARCH-INT-015 的先源码后采用顺序。本次只补齐继承的版本配对。
