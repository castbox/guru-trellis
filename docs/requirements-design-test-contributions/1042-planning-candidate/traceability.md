# #1042 关系

[需求](../../requirements/current/task-delivery-lifecycle.md) → [设计](../../design/current/task-delivery-lifecycle.md) → [测试](../../test/current/task-delivery-lifecycle.md)

- AC01、AC02 对应 R679-01/02、R694-01、R929-02 → D679-01、D694-01、D929 → T679-01、T694-01/02、T929-01。
- AC03 对应 R694-02、R912 → D694-02、D912、D944-03 → T694-03/04、T912。

[架构决定](../../architecture/adr/explicit-review-object.md) 只替代原候选补绑前置。历史观察保留在 manifest 指定的固定前驱，当前定义按上述稳定身份读取。
