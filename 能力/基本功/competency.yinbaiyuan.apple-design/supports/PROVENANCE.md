# 来源与许可

上游：[dickwu/apple-design-skill](https://github.com/dickwu/apple-design-skill)。作者与 MIT 版权主体：Peilin Wu。固定提交：[ab027f02f51572fcf494cbc182dd26b888a1d2bd](https://github.com/dickwu/apple-design-skill/tree/ab027f02f51572fcf494cbc182dd26b888a1d2bd)。获取日期：2026-12-03（Asia/Shanghai）。`git ls-remote`核对远端HEAD后，下载该提交的codeload压缩包并核对逐文件字节；原压缩包位于本次建设临时材料，长期副本与SHA256以本目录清单为准。

`apple-design/`保存132份原始文件：SKILL.md、README.md、LICENSE、scripts/pull-hig.mjs、4份配套参考、references/hig/内123份抓取页和1份人工维护的liquid-glass.md。文件逐字节保留；未复制其他宿主入口AGENTS.md/GEMINI.md/.cursorrules、Git配置和GitHub工作流，不执行这些入口。省略项与全部哈希见[manifest.json](manifest.json)。

原始Skill、人工指南、跨平台说明、历史说明和抓取程序按其[MIT许可](apple-design/LICENSE)保留版权声明。**HIG抓取文本属于Apple Inc.，不适用该MIT许可。** 原始README已明确此边界，各HIG页保留官方Source、标题与更新时间；副本为上游所提供的平台筛选/标题适配文本，不宣称苹果授权、认可或官方发行。获取该副本不等于逐页核对了官方当前版本。

KSF主方法、设计说明、情境评估和验证脚本为本次本地适配；未修改上游文件，也没有将它伪装成具有KSF受管upstream字段的Core派生对象。KSF元数据version为0.1.0；Git来源提交单独记录，不能混为同一版本。

## 标准边界

1. Web判定参照现有体验评审基本功及W3C官方解释：[文本对比度](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)、[指针目标大小](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)，本次于2026-12-03核对。普通文本4.5:1，大文本3:1的字体条件与CSS换算不能被“所有粗体”替代；24×24 CSS px的AA最低目标及例外也不能替换成HIG点单位。
2. 平台建议、英文排版、本地化和已确认产品约束分别判断；外观开关、密度和品牌不会只因上游概括被无授权删除。
3. 玻璃的CSS近似配方不是苹果规范或折射验收证据。Web折射由已存在的液态玻璃基本功实现，原生API须按实际系统/SDK复核。
4. 新版本、正式上架/符合性和重要API行为需回到对应官方原文；固定快照只提供可追溯的审查基线。上游抓取脚本仅保留为来源工具，不自动运行。

具体问题到规则的映射见[设计说明](../design-note.md)。
