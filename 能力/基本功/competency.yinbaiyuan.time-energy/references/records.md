# 时间、配置与普通记录

唯一运行入口是应用com.yinbaiyuan.time-management。能力只调用公共CLI，SQLite主库、备份及按需Markdown导出由应用代码管理，旧知识目录和Demo不作为当前来源。请求与恢复统一见[应用调用](../../competency.yinbaiyuan.time-tasks/references/local-tasks.md)，字段以当前包schema为准。

- 时间表：timetable.get返回personal及versions.personal；包含timezone、base.profiles、base.weekly、overrides、busyBlocks。timetable.update带完整合并新data及ifMatch，保留无关字段。实际占用必须完整起止或全天，保留来源说明。
- 时间条件：workspace.overview({date,mode:'compact'})的time是派生视图，execution是实际完成和推进，focusIds是个人重点。日期制度未知不当工作日，精力未报告不当精力充足；不另存一份每日安排。
- 任务时间：deferDate、plannedDate、dueDate、estimatedMinutes；计划可纯日期，时刻、估时选填。取消执行窗口，计划与日程统一；取消日程清空安排，转普通计划保留当前开始。
- 匹配配置：settings.get/update(matching)维护items，按现行schema保留无关项；本人采用或明确试行后更新，观察先留普通复盘，不新增习惯核心对象。
- 普通记录：records.list/get/create/update。category=review、date=目标日、note=复盘正文，refs用{type:'task',id}引用相关任务；与界面复盘笔记共用。category=energy记录本人精力、有效时点、来源和未知。不要向接口传不存在的任意字段，来源及说明写正文。
- 推进：tasks.progress保存text、occurredAt及选填actualMinutes；估时不等于实际投入。tasks.complete的at与actualWorkDate分别表达完成事实时间和本人说明的实际工作日。

复盘正文区分完成与推进、效果和质量依据、相关未完成与原因或未知、后续建议与已落实调整。记录保存不自动改任务状态，不顺延；时间条件和原因均注明本人、应用回执或可查成果来源，代理推断明确标注。

CAS冲突重读合并；未知写入先查原操作号，读取失败不当空。应用SQLite事务不等于与OmniFocus跨系统事务；本地与外部对齐分别核验。旧dayEtag、dayIfMatch、records.context已退出。
