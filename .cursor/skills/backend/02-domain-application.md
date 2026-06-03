为“初升高申请单 Application”生成 ORM 模型与状态机定义。

要求：
1. 支持年度维度 year
2. 支持多草稿，但提交时校验唯一
3. 包含状态枚举：
   DRAFT / SUBMITTED / VALIDATING / NEED_MATERIAL / APPROVED / REJECTED / ARCHIVED
4. 支持 previous_application_id（驳回再提交链）
5. 不实现业务逻辑，只写模型、枚举、注释
