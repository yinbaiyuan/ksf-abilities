---
id: competency.yinbaiyuan.time-tasks
name: 时间管理·任务
description: 收集待办、整理行动清单；以本地任务库完成日清与项目检查，可选按需集中接入OmniFocus。
version: 0.2.0
status: active
references: []
---
# 时间管理·任务

## 结果与入口

收集待办事项，整理行动清单；让任务更容易启动，不重新承担业务目标、质量标准或路径设计。先读 [应用调用](references/local-tasks.md) 和 [交接约定](../competency.yinbaiyuan.time-energy/references/handoffs.md)。

## 收集与整理

1. 本人交办、应用内记录及经应用接回的来源均可收集。最少标题调用 tasks.create，默认收件箱；保留原意和来源，不把整份 KSF 项目计划自动复制成个人待办。参考点子用 referenceLists.*，决定要做时才生成任务。
2. tasks.list 完整分页，检查收件箱、未整理活动任务和项目检查队列；projects.list、tags.list、settings.get(organization) 取得实际归属、层级与角色 ID。不要用项目名称猜流程角色，不根据标题猜家人分类。
3. 复用“可行动吗→如何行动→和谁做→精力深度”的判断，以实际配置标签表达。已做完才能完成，部分推进用 tasks.progress；点子保留参考清单，委派和等待保留责任与进度。业务路径缺口交原业务方法。
4. 通过 settings.get(organization) 读取使用者的整理规则及流程角色，不预设项目归属、未来池周期或个人分类。tasks.organize 按实际配置保存去向和标签；使用未来池时保留 returnTo 业务线索，拉回时用明确执行项目，不能仍留在未来池。配置不明时保留待确认，不套用发布者的个人规则。
5. 普通计划由匹配调用 tasks.arrange 保存归属、plannedDate 和选填 estimatedMinutes。推迟是最早可用条件、截止是真实期限，二者与计划分别维护；不要求执行窗口或必填估时。日程另用应用日程接口，不能靠估时虚构结束。
6. 写后 tasks.get 读回，重新完整核对收件箱、未归属及本次未整理范围。实际全部处理才称本次整理完成；跳过、未答和源失败分别列出，不能放宽筛选或把只读结果当零。应用视图和任务有效状态为准，不调用已退出的 audit/store.read/day.*。

## 到期检查

reviews.list 取得到期项目，逐项通过 tasks.list(filter.projectId) 读全，按本人事实决定现在推进、保留、不再做或澄清。决定现在推进交匹配；不把整个未来池塞进今天。

只有真实过完全部未完成事项且决定已落实，才带项目 ifMatch、完整 reviewedTaskIds、confirmed:true 调用 reviews.mark，并读回 nextReviewDate。跳过或未回答保持未检查；不阻断其他独立安排。项目检查与任务完成分别表达。

## 结束

交出去向、剩余数量、检查未决及任务稳定引用。清零、项目检查、本地保存、外部对齐与业务完成分别核验，单次成功不代表长期效果。

## 应用调用边界

时间管理搭档和四项基本功只通过 KSF 时间管理应用公共 CLI 操作业务数据。应用 ID 为 `com.yinbaiyuan.time-management`，SQLite 是唯一主库；Markdown 仅供备份和按需导出。不得直接读写数据库、原件目录、宿主会话或 OmniFocus，不运行旧桥接、AppleScript、URL Scheme 或包内旧业务脚本。应用未提供能力时返回具体接口缺口，不能绕过应用补写。

先执行 `.agents/ksf app docs com.yinbaiyuan.time-management --json`，读取当前包文档、schema 及 packageDigest；本轮已有应用选择持续有效。再用 `app exec com.yinbaiyuan.time-management <commandId> --from request.json --json`，输入 `{expectedPackageDigest,operationId,params}`。创建带 missing，更新带读取返回的 ifMatch；检查宿主和应用两层 ok。相同请求重试沿原操作号，结果未知先 operations.get；同字段冲突请本人取舍，不盲重发或覆盖。应用负责确定性校验、事务、存储、来源映射和同步，方法负责收集、判断、交流及调用。

OmniFocus 为可选工具。是否同步、范围及触发沿本人设置和有效授权；搭档只提交应用的 sync.preview/import/run/resolve/reconcile，连接、数据获取、三方合并和回写由应用代码执行。sync.import 只读导入，sync.run 按已配置范围集中双向对齐；不再使用 pull/push 或 native.audit。沿原作业号用 operations.get 查询终态，不能把提交成功当对齐完成。本地保存与外部对齐分别报告；普通收集和局部编辑不自动同步。
