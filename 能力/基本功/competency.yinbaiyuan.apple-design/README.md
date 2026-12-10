# Apple HIG 设计审查与改进

入口：[基本功](competency.md)。所属搭档：[高级交互设计师](../../搭档/partner.yinbaiyuan.senior-interaction-designer/partner.md)。对象：`competency.yinbaiyuan.apple-design@0.2.0`，ksf-abilities 来源。

将 dickwu/apple-design-skill 的规范检索、五视角审查、跨平台翻译和设计改进接入 KSF。随附原始 Skill 与 123 篇 HIG 页面、1 篇人工玻璃指南，无需依赖另一台机器的全局安装。主方法用中文，HIG 原件保持上游原文。

## 使用示例

- “请高级交互设计师用 Apple HIG 基本功审查这个 Tauri 设置页，重点看 macOS 菜单、键盘和深色模式，先交问题和改法。”
- “这组 Flutter 页面面向 iOS 和 Android，检查导航与表单，分别说明平台差异，保留现有品牌。”
- “按 HIG 改进这个 Electron 工作台，沿用既有组件，把影响阅读和操作的问题修好并验证。”
- “看看这张截图的层级、文字和玻璃位置；没有源码的部分标明待测。”

普通 Web 使用通用原则和 WCAG 口径，不要求仿造原生菜单栏。仅收藏风格参考用界面风格参考基本功；明确实现 Web 折射时由已有液态玻璃基本功承担，本方法检查材质位置与可读性。

## 资源与维护

- [原始 Skill](supports/apple-design/SKILL.md)：五视角、完整主题索引和改进过程。
- [HIG 索引](supports/apple-design/references/hig-lookup.md)：官方页面摘要、更新时间和范围。
- [跨平台翻译](supports/apple-design/references/cross-platform.md)、[代码审查](supports/apple-design/references/code-audit.md)、[历史原则](supports/apple-design/references/heritage.md)。
- [来源与许可](supports/PROVENANCE.md)、[逐文件哈希](supports/manifest.json)、[设计与适配依据](design-note.md)。
- [情境题](evals/cases.json)、实际走查产物（历史原件由来源项目保留）、验证范围（历史原件由来源项目保留）。

用 `python3 scripts/verify-resources.py`（当前目录）核对固定副本的完整性；命令只检查文件和哈希，不联网、不执行上游脚本，也不评价界面效果。更新须明确选取新提交，比较原始 Skill、索引与受影响页面，重新生成清单并复核适配差异；不能将浮动 main 静默写入既有副本。

当前 active 表示可发现和采用。结构检查、当前Agent情境走查、独立会话与真实用户效果分别记录；尚无真实产品改善或真人研究结论。
