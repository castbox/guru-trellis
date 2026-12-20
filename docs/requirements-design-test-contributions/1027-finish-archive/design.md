## D1027 归档完整性

R1027 沿用原职责。工作流和 guru-finish-work 分开说明手动结果与正式状态。guru-finish-task 从活动记录走 closure_completed，唯一正式事务走 finish_reentry。正式投影后的首次发布可凭原 resume_finish 与 Closure 关系接续，不能要求提前存在发布阶段才生成的事务文件。发布前检查本地归档两文件，保留目标分支回读。仅回读会让缺件先进入远端。

delivery_reactivate_shared_archive 与 delivery_reactivate_existing_implementation 共用 read_shared_archive。先解析提交并核验目标包含该提交，再从该版本读取 task.json 和 finish-summary.json。缺件沿 reactivate_blocked 和 shared_archive_mismatch 在 reason_refs 返回实际缺失路径，不申请后继资源。无需额外查询或新状态。文件齐全仍执行原资格校验。验证见 T1027。
