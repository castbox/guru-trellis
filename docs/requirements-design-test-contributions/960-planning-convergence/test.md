## T960-01 / SC960-PLANNING：区分规划行为与方法效果

[R960-01](../../requirements/current/review-sufficiency.md) → [D960-01](../../design/current/review-sufficiency.md)。沿用 [T826-03、T826-04](../../test/current/behavior-validation-method.md) 的匿名对照与定向分发方法。用相同起点和旧候选，对照工具记录、首稿、修订与原评审复核，检查关键调查是否先于选择、同源问题是否一起解决、必要隔离是否保留。另用未查清前提却继续增加补偿的退回场景，观察主控再次派工前的决定。

#960 D1 的两组探针都观察到共享书架保留三页与两项收藏，关闭临时视图后原位置仍可用，摘录保持独立。两组各需一次复审，未观察到无效往返减少。改版对旧调用兼容性的证据较弱。主控样本只观察到首条调度指令。首次探针耗时不能推出普遍提速，现有类的探针也不证明新消息路由或磁盘恢复。

实际记录见 Task `960-planning-convergence` 第 0 代 Delivery `2588f9d8-eda5-4d27-b159-b4f1e834df78` 的 `validation/implementation.md`（V1–V4）。本地安装与重应用只证明受检投影，不证明外部采用、正式来源锁定或完整升级与发布矩阵。
