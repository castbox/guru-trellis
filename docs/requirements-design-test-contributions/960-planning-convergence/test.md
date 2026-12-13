## T960-01 / SC960-PLANNING：区分规划行为与方法效果

[R960-01](../../requirements/current/task-delivery-lifecycle.md#r960-01--beh960-planning在决定前核实关键前提) → [D960-01](../../design/current/task-delivery-lifecycle.md#d960-01--con960-planning在原规划入口完成三次判断)。沿用 [T826-03、T826-04](../../test/current/behavior-validation-method.md) 的匿名对照与定向分发方法。用相同起点和旧候选，对照工具记录、首稿、修订与原评审复核，检查关键调查是否先于选择、同源问题是否一起解决、必要隔离与既有调用方兼容性是否保留。另用未查清前提却继续增加补偿的退回场景，观察主控再次派工前的决定。

#960 D1 的阅读器样本中，两组探针都观察到共享书架保留三页与两项收藏，关闭临时视图后原位置仍可用，摘录保持独立；两组各需一次复审，未观察到无效往返减少。随后在 `authoring.md` 补齐“保留既有调用方兼容性”约束，并在独立只读子 Agent 上补跑可暴露行为 2 与行为 3 的匿名对照（`validation/comparison/`）：行为 2 中改版彻底移除废弃双 store 衍生的 `view_id` 复杂度并原样保留 `focus_item(item_id)` 单参合同，原版仍残留可选 `view_id` 及下游迁移义务；行为 3 中改版明确中止第 3 轮补丁栈并要求原 Author 对比共享简案、不以轮次放行且不增设留痕轮次。单一受控样本不推出普遍提速或下游全链效果。

实际记录与可复核材料见 Task `960-planning-convergence` 第 0 代 Delivery `2588f9d8-eda5-4d27-b159-b4f1e834df78` 的 `validation/implementation.md`（V1–V4）及 `validation/comparison/README.md`。本地安装与重应用只证明受检投影，不证明外部采用、正式来源锁定或完整升级与发布矩阵。
