# 构造案例：审批重提、历史与分层

使用：检验ER、组件和上游变化的方法；这是逻辑设计示例，不是已实现系统，图源未渲染。

## 明确输入
申请可处于草稿，未必已有提交；原版每申请至多一次提交，拟调整为可多轮提交。每次提交保留快照，最多产生一个最终结论。已提交内容和结论需保留历史；审批人与历史访问权限尚待产品确认。

## 候选逻辑模型
申请Request有稳定request_id；提交Submission有submission_id、request_id、sequence、snapshot；结论Outcome有outcome_id、submission_id、result。它们是逻辑字段，不指定数据库。

关系：一申请对应0到多次提交，每次提交只属于一申请；一提交对应0或1个最终结论，每结论只属于一次提交。候选唯一约束为(request_id, sequence)及Outcome.submission_id；引用须有效，已提交快照不得被新提交覆盖。删除／保留期限／历史访问权限是未决，不自行级联删除。

```plantuml
@startuml
entity Request {
  * request_id
}
entity Submission {
  * submission_id
  request_id
  sequence
  snapshot
}
entity Outcome {
  * outcome_id
  submission_id
  result
}
Request ||--o{ Submission : 提交轮次
Submission ||--o| Outcome : 最终结论
@enduml
```

## 组件候选
入口适配器将请求转为用例输入；用例维护提交／审批规则并依赖最小存储端口；存储适配器负责实际持久化；装配点绑定接口与实现。身份与对象级权限的强制校验有明确服务端位置，不能只隐藏按钮。单部署已足够，不据此引入微服务。

```plantuml
@startuml
package 输入层 {
 [入口适配器] as Entry
}
package 应用层 {
 [用例] as Usecase
 interface 存储端口 as Port
}
package 基础设施 {
 [存储适配器] as Storage
 [装配点] as Composition
}
Entry --> Usecase : 调用
Usecase --> Port : 使用接口
Storage ..|> Port : 实现
Composition --> Usecase : 注入
Composition --> Storage : 绑定
@enduml
```

箭头表达源码依赖与装配；运行时实际存储调用由注入实现承接，不把用例写成依赖具体Storage类。存储失败时不能假报提交成功；是否允许重试要有稳定提交身份与明确幂等规则。

## 变化检查
从至多一次提交改为多轮，重查请求到提交的基数、序号唯一性、快照不可变性、结论归属、现行接口能否明确当前轮次、旧数据的兼容解释与验收。输入层形式若未受影响可保留；不能只改ER箭头而沿用覆盖旧快照的实现。

若产品改为同一提交可有多名审批人／多个结论，本例的结论唯一性就不再成立，返回产品明确终态与并行规则后再设计，不能照抄该图。
