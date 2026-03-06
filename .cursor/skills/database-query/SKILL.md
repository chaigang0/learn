---
name: database-query
description: 对 ceshi 数据库进行增删改查操作。当用户提到查数据库、查表、查用户、查费用、插入数据、更新数据、删除数据、写SQL时使用。
---

# 数据库查询助手

数据库：`ceshi`（127.0.0.1，root/123456）

## 执行流程

1. 先调用 MCP `connect_db` 工具连接数据库：
   - host: `127.0.0.1`
   - user: `root`
   - password: `123456`
   - database: `ceshi`
2. 不确定表结构时，调用 MCP `describe_table` 或参考 [schema.md](schema.md)
3. 根据用户需求构造 SQL，选择对应 MCP 工具执行：
   - 查询（SELECT）→ 调用 `query` 工具
   - 增删改（INSERT / UPDATE / DELETE）→ 调用 `execute` 工具
4. 将结果整理后以自然语言返回给用户

## MCP 工具说明

| 工具 | 用途 |
|------|------|
| `connect_db` | 连接数据库（每次对话开始时调用） |
| `query` | 执行 SELECT 查询 |
| `execute` | 执行 INSERT / UPDATE / DELETE |
| `list_tables` | 列出所有表 |
| `describe_table` | 查看表结构 |

## 注意事项

- 每次对话开始前必须先调用 `connect_db`
- DELETE / UPDATE 必须带 WHERE 条件，禁止全表操作
- 不确定表结构时先调用 `describe_table` 或查阅 [schema.md](schema.md)
