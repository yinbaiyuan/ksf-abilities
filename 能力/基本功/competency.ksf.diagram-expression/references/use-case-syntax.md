# 用例图本地语法

用途：表达外部角色、系统边界、角色目标及用例关系。先读本页即可编写常用用例图；涉及通用字体、配色、注释或输出时再读[通用写法](common-syntax.md)。本页代码块均为可独立渲染的模拟例子，不需要联网、外部include或其他源码。

## 索引

- 声明与边界：actor、usecase、别名、rectangle、package。
- 关系：参与、include、extend、角色与用例泛化。
- 图注与布局：note、换行、方向、颜色。
- 完整例子：最小图、包含与扩展、泛化与分组。
- 排错与语义检查：文末对照表。

## 声明、别名与系统边界

| 目的 | 写法（片段） | 含义 |
| --- | --- | --- |
| 外部角色 | `actor "申请人" as Applicant` | 显示名可用中文；后续关系使用Applicant。 |
| 用例 | `usecase "提交申请" as Submit` | 用例名称应是角色目标，而非按钮或内部函数名。 |
| 系统边界 | `rectangle "申请系统" { ... }` | 花括号中放系统提供的用例，外部角色通常在外。 |
| 功能分组 | `package "申请管理" { ... }` | 是组织视图，不自动增加另一套系统边界或调用关系。 |
| 多行显示名 | `usecase "审批申请\n扩展点：审批决定" as Review` | `\n`用于标签内主动换行。 |
| 颜色/标签 | `usecase "导出" as Export <<可选>> #LightYellow` | 仅作表达；必须解释自定义标签，不能让颜色替代含义。 |

别名使用简单英文或下划线并在本图唯一。先声明再连接，避免拼错别名时PlantUML自动产生另一个对象。相同显示名也要用不同别名区分真实对象；不要依赖中文空格或标点作标识符。

## 最小可运行图

输入：申请人可提交申请；审批人可审批申请。两条参与线只表示交互，不定义流程先后。

```plantuml
@startuml
!pragma layout smetana
left to right direction
title 用例：角色与目标（模拟）
actor "申请人" as Applicant
actor "审批人" as Reviewer
rectangle "申请系统" {
  usecase "提交申请" as Submit
  usecase "审批申请" as Review
}
Applicant -- Submit
Reviewer -- Review
@enduml
```

## 关系方向与选择

| 关系 | 写法（片段） | 使用条件 |
| --- | --- | --- |
| 参与 | `Applicant -- Submit` | 角色与用例交互；不用箭头暗示先执行谁。 |
| 包含 | `Submit ..> Check : <<include>>` | 基础用例执行中必须发生被包含行为；箭头指向被包含用例。 |
| 扩展 | `Reject ..> Review : <<extend>>` | 在明确条件与扩展点向基础用例增加行为；箭头指向基础用例。 |
| 角色泛化 | `Senior --|> Reviewer` | 特化角色具备一般角色的参与能力；空心三角指向一般角色。 |
| 用例泛化 | `Online --|> Submit` | 特化用例保持一般用例的目标和约定；空心三角指向一般用例。 |

`..>`只画虚线依赖箭头，本身不会自动成为include/extend；必须写关系标签，并核对语义。箭头方向不能仅靠把词写在边上来修正。

include不是“下一步”：若“创建订单后付款”只是流程先后，用活动图。extend也不等于任意可选功能：基础用例要有独立意义，扩展要有明确条件及扩展点。权限继承不能只凭岗位上下级推定角色泛化。

## 包含、扩展与条件注释

输入：提交必定检查必填项；审批决定为驳回时，在审批决定扩展点执行驳回行为。条件来自模拟输入。

```plantuml
@startuml
!pragma layout smetana
left to right direction
title 用例：包含与条件扩展（模拟）
actor "申请人" as Applicant
actor "审批人" as Reviewer
rectangle "申请系统" {
  usecase "提交申请" as Submit
  usecase "检查必填项" as Check
  usecase "审批申请\n扩展点：审批决定" as Review
  usecase "驳回申请" as Reject
}
Applicant -- Submit
Reviewer -- Review
Submit ..> Check : <<include>>
Reject ..> Review : <<extend>>
note bottom of Reject
条件：审批人选择驳回
扩展点：审批决定
end note
@enduml
```

`note right of Alias : 一行说明`可写单行注释；多行注释使用 `note ...` 到 `end note`。注释附着对象只说明对象，不额外建立业务关系。条件未知时，在正文或图注标明待确认，不把例子的条件带入真实业务。

## 泛化、分组与样式

输入：高级审批人可完成一般审批人的审批目标；线上提交是提交申请的一个特化方式。两种泛化相互独立。

```plantuml
@startuml
!pragma layout smetana
left to right direction
title 用例：泛化与功能分组（模拟）
actor "审批人" as Reviewer
actor "高级审批人" as Senior
actor "申请人" as Applicant
rectangle "申请系统" {
  package "申请管理" {
    usecase "提交申请" as Submit
    usecase "线上提交" as Online <<特化>> #LightYellow
  }
  usecase "审批申请" as Review
}
Senior --|> Reviewer
Reviewer -- Review
Applicant -- Submit
Online --|> Submit
note bottom of Online : 特化保留提交申请的基本目标
@enduml
```

布局默认可上下排列，`left to right direction`适合角色在左、目标在右的阅读方向；`top to bottom direction`恢复上下方向。`A -right-> B`等方向修饰会影响布局和画线，但不能改动真实关系来换取位置。Smetana对布局提示的效果以实际输出为准。

## 常见错误与修正

| 现象 | 先检查 | 修正 |
| --- | --- | --- |
| 多出一个无名或同名用例 | 关系中的别名与声明是否相同 | 统一别名，显式声明所有对象。 |
| include或extend指向反了 | 箭头末端实际落在哪个用例 | 包含指向被包含行为；扩展指向基础用例。 |
| 把功能执行顺序画成用例依赖 | 是否只有“然后”而无包含/扩展语义 | 顺序改用活动图；用例图只保留目标关系。 |
| 角色被画进系统内部 | rectangle花括号范围 | 将外部角色声明移到边界外；内部模块交组件图。 |
| 标签重叠 | 是否把全部条件塞进用例名 | 用短目标名，条件移到图注，必要时拆图。 |
| 花括号或引号未闭合 | rectangle/package块和显示名 | 补成对符号；保留源码，根据真实报错定位。 |

交付前按输入逐项检查角色、目标、边界、关系类型、箭头方向和条件。可渲染不能证明关系正确；只有布局变化时，不应连带改变专业语义。
