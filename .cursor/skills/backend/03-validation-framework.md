设计一个“校验编排框架”，用于对接户籍、房产等外部接口。

要求：
1. 定义 ValidationRun / ValidationStep ORM 模型
2. 使用 action_code（字符串）注册校验步骤
3. 提供 ValidationService 抽象类
4. 支持记录每一步的请求摘要、回执引用、耗时
5. 不实现具体接口调用
