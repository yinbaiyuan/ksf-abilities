# 分层组件图本地语法

用途：表达组件职责、层/边界、接口及静态依赖。技术主责先给组件与关系；本页负责写法和检查。package不自动形成架构分层规则，箭头也不自动表示运行次序。文字与样式的共用写法见[通用写法](common-syntax.md)。

## 对象、分组与接口

| 目的 | 写法（片段） | 说明 |
| --- | --- | --- |
| 组件 | `component "申请服务" as Service` | 显示名与别名分开，关系使用唯一别名。 |
| 简写组件 | `[申请服务] as Service` | 同样能声明组件；本包优先component使类型明确。 |
| 接口 | `interface "申请仓储" as Repository` | 接口本身可独立声明，不自动由某组件实现。 |
| 接口简写 | `() "申请仓储" as Repository` | 棒棒糖式接口声明；与interface声明用途相同。 |
| 层/功能分组 | `package "应用层" { ... }` | 分组名称由输入决定，不凭颜色/位置增加层规则。 |
| 外部边界 | `rectangle "外部系统" { ... }` | 明确系统范围；内部组件不因此成为用例角色。 |
| 端口 | 在组件块内写 `port "请求入口" as InPort` | 表达交互点；协议和方向须由技术输入明确。 |
| 说明标签 | `component "存储适配器" as Store <<adapter>>` | 自定义构造型只作说明；在图注解释含义。 |

有些对象支持其他容器（node、database等），但不要为了图好看混淆逻辑组件与真实部署节点。部署位置、协议和物理拓扑有独立目的时单独成图。

## 连线、实现与方向

| 写法（片段） | 本包默认意义 | 检查 |
| --- | --- | --- |
| `UI ..> Service : 调用` | UI使用/依赖Service | 使用方指向被使用方，不是返回值方向。 |
| `Service ..> Repository : 依赖` | 服务依赖仓储抽象 | 不因为实现由存储提供就把箭头倒过来。 |
| `Adapter ..|> Repository : 实现` | 适配器实现接口 | 空心三角指向接口；它不是普通调用。 |
| `UI --> Service : 请求` | 有方向的交互连接 | 若用于请求/数据流，图例须与静态依赖区分。 |
| `Adapter -- Repository : 提供` | 无方向连接，用标签说明提供关系 | 不自动等于实现；若要明确实现优先用空心三角。 |

不能在同一图里无图例混用“箭头表示依赖”和“箭头表示响应”。默认只画静态依赖；确需表达调用/事件/数据流时逐边标义，复杂时间顺序交给单独的活动或其他适用图。

## 最小分层组件图

模拟技术输入：界面调用申请服务；服务依赖仓储抽象；存储适配器实现该接口。

```plantuml
@startuml
!pragma layout smetana
title 组件：申请提交（静态依赖，模拟）
package "交互层" {
  component "申请界面" as UI
}
package "应用层" {
  component "申请服务" as Service
  interface "申请仓储" as Repository
}
package "基础设施层" {
  component "存储适配器" as Adapter
}
UI ..> Service : 调用
Service ..> Repository : 依赖
Adapter ..|> Repository : 实现
legend bottom
虚线箭头：使用方依赖被使用方
空心三角：组件实现接口
分组：职责层，不表示运行次序
endlegend
@enduml
```

## 多接口与系统边界

输入：申请服务依赖通知接口；通知适配器实现它并通过外部消息接口对接外部系统。外部消息系统的内部结构未给出，保持黑盒。

```plantuml
@startuml
!pragma layout smetana
left to right direction
title 组件：通过接口隔离外部系统（模拟）
rectangle "申请系统" {
  component "申请服务" as Service
  interface "通知接口" as Notice
  component "通知适配器" as Adapter <<adapter>>
  Service ..> Notice : 依赖
  Adapter ..|> Notice : 实现
}
rectangle "外部消息系统" {
  () "消息接收接口" as ExternalAPI
}
Adapter ..> ExternalAPI : 调用
note bottom of ExternalAPI
只表示已给出的接口边界
不推定内部存储或消息可靠性
end note
@enduml
```

提供/使用接口的圆圈表现形式受渲染样式影响，接口名和关系图例必须保留，不能仅凭圆圈的位置让读者猜提供者。错误恢复、重试和幂等需要技术流程输入，不从适配器名称自动推定。

## 组件端口与嵌套分组

输入：接收组件通过请求入口接收调用；处理组件使用接收组件给出的结果接口。本例仅验证端口写法，不定义网络监听或线程模型。

```plantuml
@startuml
!pragma layout smetana
title 组件：端口与分组（模拟）
package "接入层" {
  component "接收组件" as Receiver {
    port "请求入口" as InPort
  }
}
package "应用层" {
  package "处理模块" {
    component "处理组件" as Handler
  }
  interface "结果接口" as Result
}
component "调用方" as Client
Client ..> InPort : 请求
Receiver ..|> Result : 实现
Handler ..> Result : 依赖
@enduml
```

端口别名同样在本图唯一；连接到端口而非组件整体时必须是输入已给出的边界。Smetana或不同版本的端口位置不保证一致，以实际渲染核对；不能靠移动端口改变依赖含义。

## 布局与职责注释

- `left to right direction`或`top to bottom direction`设置阅读方向。
- `skinparam componentStyle rectangle`可采用矩形组件样式；只改外观，不改组件类型。
- `note right of Service : 负责申请行为编排`附着单行说明；多行以 `end note`收口。
- 层内组件太多时，按专业职责拆图，正文引用跨图接口；不能把跨图连接丢掉。
- 不把布局用隐藏连接当作真实依赖。若为了布局加入隐藏线，要显式在源码注释中注明仅布局，并在专业核对时排除它；能用分组与方向解决就优先采用。

## 常见错误与修正

| 问题 | 修正 |
| --- | --- |
| 图中像有依赖环，却只是请求/响应两条边 | 明确当前图是静态依赖还是交互；返回值不要画成反向依赖。 |
| 实现箭头指向组件而非接口 | 确认提供者/接口身份；空心三角朝接口。 |
| 因层的上下位置断定禁止跨层 | 层规则由技术输入说明；图本身不自动制定依赖限制。 |
| package里的组件被漏画或边落错对象 | 检查花括号、唯一别名及所有连线的两端。 |
| 将数据库实体当作业务组件 | 确认目的；数据关系读ER文档，部署和存储适配器另有各自语义。 |
| 用颜色表示接口却未写类型 | 显式interface及图例，颜色只辅助辨认。 |
| 缺接口定义仍为了分层新增接口 | 返回架构设计补依据，不为套示例而增加抽象。 |

交付前逐边核对使用方、被使用方、接口与实现者，逐层核对职责及边界。检查阅读方向和箭头落点，不能以“分层整齐”替代架构正确性。
