---
id: competency.yinbaiyuan.time-energy
name: 时间管理·精力
description: 安排时间节奏、调节精力状态。用于开工看容量、请假／占用变化及本人报告疲劳；读取实例规则和真实来源，交付可用窗口、状态变化与未知，调用应用保存规则和状态。
version: 0.1.0
status: active
references: []
---
# 时间管理·精力

## 结果与输入

安排时间节奏，调节精力状态。提供有来源的时间条件与本人状态，具体任务分配交匹配。共用 [调用与结构](references/records.md) 和 [交接约定](references/handoffs.md)。

## 安排与调节

1. timetable.get 读取时区、基础日模板、星期映射、日期例外和真实占用；workspace.overview({date,mode:'compact'}) 读取目标日派生条件。缺失或读取失败保留未知，不把工作日模板当真实排班。
2. 固定制度和节假日、调休、请假均通过应用时间表表达。来源须来自本人或可核对材料，不凭周几认定法定工作日；缺接口时提出应用缺口，不直接访问日历、OmniFocus 或业务文件。
3. 有空不等于有精力。只采用本人已报告的精力及有效时点；records.list/get 读取先前说明，records.create/update(category='energy') 保存本次状态和来源，实际占用写 timetable.update。临时状态不改成长久偏好。
4. 时间表用途只是建议和保留意愿，不要求排满；容量只按有依据的片段核算。未知时可以给候选、说明不确定性，本人明确选择仍能保存，不能用未知精力或日期性质替本人否决。
5. 规则改变用时间表 CAS 保存完整新值且保留无关字段，日期例外只影响该日。疲劳或被占用时建议休息、减少投入或换事，由本人选择；不自动补到夜间，不从一次情况认定长期规律。

## 结束

返回目标日、时间条件、用途、实际占用、本人状态、来源和未知，交匹配使用。长期作息从当前使用者配置取得；提高精力、主动监控和提醒仍需进一步依据，不擅自启用后台任务或医疗判断。

## 应用调用边界

时间管理搭档和四项基本功只通过 KSF 时间管理应用公共 CLI 操作业务数据。应用 ID 为 `com.yinbaiyuan.time-management`，SQLite 是唯一主库；Markdown 仅供备份和按需导出。不得直接读写数据库、原件目录、宿主会话或 OmniFocus，不运行旧桥接、AppleScript、URL Scheme 或包内旧业务脚本。应用未提供能力时返回具体接口缺口，不能绕过应用补写。

先执行 `.agents/ksf app docs com.yinbaiyuan.time-management --json`，读取当前包文档、schema 及 packageDigest；本轮已有应用选择持续有效。再用 `app exec com.yinbaiyuan.time-management <commandId> --from request.json --json`，输入 `{expectedPackageDigest,operationId,params}`。创建带 missing，更新带读取返回的 ifMatch；检查宿主和应用两层 ok。相同请求重试沿原操作号，结果未知先 operations.get；同字段冲突请本人取舍，不盲重发或覆盖。应用负责确定性校验、事务、存储、来源映射和同步，方法负责收集、判断、交流及调用。

OmniFocus 为可选工具。是否同步、范围及触发沿本人设置和有效授权；搭档只提交应用的 sync.preview/import/run/resolve/reconcile，连接、数据获取、三方合并和回写由应用代码执行。sync.import 只读导入，sync.run 按已配置范围集中双向对齐；不再使用 pull/push 或 native.audit。沿原作业号用 operations.get 查询终态，不能把提交成功当对齐完成。本地保存与外部对齐分别报告；普通收集和局部编辑不自动同步。
