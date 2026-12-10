---
id: competency.yinbaiyuan.time-matching
name: 时间管理·匹配
description: 选择任务、分配时间精力；复用个人规则与经验核算容量，本地保存即成立，外部同步另报告。
version: 0.2.0
status: active
references:
  - competency.yinbaiyuan.time-energy@0.2.0
  - competency.yinbaiyuan.time-tasks@0.2.0
---
# 时间管理·匹配

## 结果与输入

选择任务，分配时间精力。输入应用任务、本人目标与期限、精力给出的时间条件、当前已选和匹配配置。按需读取引用的任务与精力正文；共用 [交接约定](../competency.yinbaiyuan.time-energy/references/handoffs.md) 与 [接口结构](../competency.yinbaiyuan.time-energy/references/records.md)。

## 选择与分配

1. workspace.overview、tasks.list/get 取得当前事实；必要项目事实经应用 links.* 回源。结合推迟、计划、截止、父任务／项目状态及标签判断可用性，不只看标题。未来计划不因为旧推迟已过就提前推荐，截止风险单独提示。
2. 根据本人最新主线和实际状态选择；时间表、学习、管理、生活、休息与固定占用一起考虑，不把短估时或容易勾选当重要性。任务和日程不重复计算容量，未知估时和精力保持未知。
3. 从 timetable 与 settings.get(matching) 读取用途及偏好，形成时间建议。本人持续授权足够时可采用这些建议直接安排，不逐项问分钟；日期明确但未定时刻可仅存纯日期，estimatedMinutes 选填。原自动窗口仅是选时参考，不再保存执行范围。既有晨间学习及晚间休息取自个人配置，不硬编码给所有用户。
4. 只有建议时明确说建议；本人选择及已授权安排通过 tasks.arrange 一次保存 container、plannedDate、可选 estimatedMinutes，写后读回即本地成立。plannedDate 可 date、floating 或 datetime。修改日期不改真实 dueDate，不自动改 deferDate；不存在必须“窗口＋预算”才能保存的要求。规则、容量、重叠、休息与精力只提醒，不能阻止本人选择。
5. 需要固定占用时用 tasks.setAppointment，明确完整起止或全天，携带任务与时间表两个版本；计划和日程是一份安排。取消日程清空安排，转普通计划保留当前开始；具体校验由应用执行。不得按预计时长猜日程结束，也不声称已创建外部日历。
6. 新变化只调整受影响任务，保留已经推进和完成事实；不排满、不自动把积压承诺为今天。未定时间沿使用者已采用的未来池去向，已有有效后续安排不因复盘又覆盖。

## 偏好与结束

匹配偏好属于应用 matching 配置，不新增习惯对象。settings.get/update 保留现有 items；观察先作为普通复盘记录，只有本人采用或明确试行才按现行 schema 保存偏好，并保留依据。一次未完成不能证明时段不适合。

输出重点、建议时间或已保存计划、未选及关键理由；本地保存与外部对齐分别报告。不直接运行旧匹配脚本、写每日安排副本或维护 OmniFocus 字段映射。

## 应用调用边界

时间管理搭档和四项基本功只通过 KSF 时间管理应用公共 CLI 操作业务数据。应用 ID 为 `com.yinbaiyuan.time-management`，SQLite 是唯一主库；Markdown 仅供备份和按需导出。不得直接读写数据库、原件目录、宿主会话或 OmniFocus，不运行旧桥接、AppleScript、URL Scheme 或包内旧业务脚本。应用未提供能力时返回具体接口缺口，不能绕过应用补写。

先执行 `.agents/ksf app docs com.yinbaiyuan.time-management --json`，读取当前包文档、schema 及 packageDigest；本轮已有应用选择持续有效。再用 `app exec com.yinbaiyuan.time-management <commandId> --from request.json --json`，输入 `{expectedPackageDigest,operationId,params}`。创建带 missing，更新带读取返回的 ifMatch；检查宿主和应用两层 ok。相同请求重试沿原操作号，结果未知先 operations.get；同字段冲突请本人取舍，不盲重发或覆盖。应用负责确定性校验、事务、存储、来源映射和同步，方法负责收集、判断、交流及调用。

OmniFocus 为可选工具。是否同步、范围及触发沿本人设置和有效授权；搭档只提交应用的 sync.preview/import/run/resolve/reconcile，连接、数据获取、三方合并和回写由应用代码执行。sync.import 只读导入，sync.run 按已配置范围集中双向对齐；不再使用 pull/push 或 native.audit。沿原作业号用 operations.get 查询终态，不能把提交成功当对齐完成。本地保存与外部对齐分别报告；普通收集和局部编辑不自动同步。
