---
id: competency.yinbaiyuan.time-feedback
name: 时间管理·反馈
description: 复盘效果、改进运行。用于收工复盘、补充实际推进和安排变化；读取真实完成、核对相关未勾选情况，将后续行动交匹配、经验作为有来源候选，原因未知不推断。
version: 0.1.0
status: active
references:
  - competency.yinbaiyuan.time-energy@0.1.0
  - competency.yinbaiyuan.time-tasks@0.1.0
  - competency.yinbaiyuan.time-matching@0.1.0
---
# 时间管理·反馈

## 结果与输入

复盘实际效果，改进运行方式。输入目标日期、应用中的实际完成、推进、相关未完成及本人说明。按需读 [接口结构](../competency.yinbaiyuan.time-energy/references/records.md)、[交接约定](../competency.yinbaiyuan.time-energy/references/handoffs.md) 与任务包应用入口。

## 复盘与改进

1. workspace.overview({date,mode:'compact'}) 的 execution 取得真实完成与推进，time.selected、focusIds、到期及本人明确提到的事项确定本次范围；records.list({date}) 读取已有复盘。已完成历史和当前状态分别看，撤销、重复下一实例不等于上一轮失败。
2. 只核对本次相关未完成，不追问整个积压。请本人补充漏勾、部分推进、未开始或安排改变，已有事实不重复问；原因、质量、精力和实际耗时无依据均保持未知，不能从勾选状态推测现实。
3. tasks.progress 保存一句实际推进，耗时选填。真实完成后按明确依据调用 tasks.complete，at 与 actualWorkDate 分开；部分推进不补勾。不把用户未报告的工作或技术测试伪装成业务完成。
4. 使用 records.create/update，category='review'、date=目标日、refs 引用相关任务，note 保存“完成与推进、效果与质量、未完成及原因、后续调整”。这是普通记录；不使用旧 day.review/dayEtag，也不重建核心反馈对象。先读取版本再保存，保留其他字段，读回核对。
5. 后续逐项交匹配或任务：继续投入、改计划、暂存未来池或待确认；已有本人新安排保留，不自动把未完成滚到明天。原因不答可先保存已知和未知，不伪造全零日报。
6. 有依据的改进作为复盘候选写清来源；本人采用后交精力或匹配更新对应配置。不强迫每日产出经验，不自动修改能力定义、长期作息或正式 KSF 项目验收。

## 失败与结束

读取失败或外部未对齐时标明覆盖范围和未知，仍可保存本人已经说明的事实。结果未知沿原操作号核对，失败保留输入。交付已保存复盘、已落实后续和仍待决定的事项；第三方上报和后台提醒另行授权。

## 应用调用边界

时间管理搭档和四项基本功只通过 KSF 时间管理应用公共 CLI 操作业务数据。应用 ID 为 `com.yinbaiyuan.time-management`，SQLite 是唯一主库；Markdown 仅供备份和按需导出。不得直接读写数据库、原件目录、宿主会话或 OmniFocus，不运行旧桥接、AppleScript、URL Scheme 或包内旧业务脚本。应用未提供能力时返回具体接口缺口，不能绕过应用补写。

先执行 `.agents/ksf app docs com.yinbaiyuan.time-management --json`，读取当前包文档、schema 及 packageDigest；本轮已有应用选择持续有效。再用 `app exec com.yinbaiyuan.time-management <commandId> --from request.json --json`，输入 `{expectedPackageDigest,operationId,params}`。创建带 missing，更新带读取返回的 ifMatch；检查宿主和应用两层 ok。相同请求重试沿原操作号，结果未知先 operations.get；同字段冲突请本人取舍，不盲重发或覆盖。应用负责确定性校验、事务、存储、来源映射和同步，方法负责收集、判断、交流及调用。

OmniFocus 为可选工具。是否同步、范围及触发沿本人设置和有效授权；搭档只提交应用的 sync.preview/import/run/resolve/reconcile，连接、数据获取、三方合并和回写由应用代码执行。sync.import 只读导入，sync.run 按已配置范围集中双向对齐；不再使用 pull/push 或 native.audit。沿原作业号用 operations.get 查询终态，不能把提交成功当对齐完成。本地保存与外部对齐分别报告；普通收集和局部编辑不自动同步。
