# 时间管理应用调用

搭档和四项基本功只操作应用 com.yinbaiyuan.time-management 的公共 CLI。应用代码独占数据获取、SQLite读写、OmniFocus连接、映射、合并、回写和恢复；能力不直接操作外部工具、数据库、宿主会话或旧文件。缺能力就报具体接口缺口，不绕过应用补写。

先 app docs 读当前包文档、摘要及 docs/schema.json，再 app exec。请求为 {expectedPackageDigest,operationId,params}；创建带params.ifMatch=missing，更新带读取返回的版本。宿主ok和应用ok均须成功；同步还须作业终态。未知结果先operations.get原号，不盲重发。

| 需要 | 当前应用接口 |
| --- | --- |
| 收集、读取、整理 | tasks.create/list/get/organize/move/update |
| 归属、层级和流程角色 | projects.*、tags.*、settings.get(organization) |
| 普通计划 | tasks.arrange/reschedule/unschedule；推迟、计划、截止、预计时长 |
| 固定或全天日程 | tasks.appointments/setAppointment/cancelAppointment/convertToPlan |
| 推进、完成和撤销 | tasks.progress/complete/reopen/drop |
| 当日事实与增量 | workspace.overview({date,mode:'compact'})、workspace.changes |
| 到期检查 | reviews.list/mark；实际完整过完再标检查 |
| 时间及匹配配置 | timetable.get/update、settings.get/update(matching) |
| 复盘及状态 | records.list/get/create/update，review及energy普通记录类别 |
| 参考点子与生成行动 | referenceLists.*；不参与任务统计 |
| KSF工作关联 | links.projects/objects；个人完成不联动正式验收 |
| 主动同步及恢复 | sync.configure/preview/status/import/run/resolve/reconcile、operations.get |

任务列表分页到nextOffset=null。普通收集和局部修改默认仅本地；接入开关、范围和授权具备时才提交集中作业。sync.import只读导入；sync.run由应用代码获取、合并和更新，沿原作业号核对。旧store.read、audit、day.*、records.read/write/context、sync.pull/push、native.audit均退出当前入口。

日常收件箱按应用的待分配透视读取：tasks.list({filter:{needsOrganization:true}}) 完整分页，逐项采用 organization.reasons 说明缺项目、缺哪类标签或未定计划；tasks.get 使用相同判定。补全后重新查询，不在基本功重写判断。workspace.overview.inbox 提供同一范围的数量；filter.container=inbox 仍只表示物理未归项目来源，不能代替日清核对。将来也许与已关闭事项不混入；计划允许纯日期，估时、截止和重复不作为缺项。

规则、容量、重叠、休息及精力只提供建议，不代替本人决定。普通计划可纯日期、时刻与估时选填；日程仍须合法完整起止或全天。引用、格式、CAS及日程完整性由应用校验。
