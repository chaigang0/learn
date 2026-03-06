---
name: report-generator
description: 从数据库查询数据并生成分析报告。当用户要求生成报告、数据分析、汇总数据、出一份数据报表时使用。
---

# 报告生成助手

## 依赖 Skill

本 skill 组合以下两个 skill 协同工作：
- **database-query**：负责连接数据库、执行查询、获取数据
- **code-review**：负责审查生成的 SQL，确保安全无误再执行

## 执行流程

1. **理解需求**：明确用户要分析什么数据、什么维度
2. **审查 SQL**（调用 code-review 规范）：
   - 构造 SQL 后先自我审查：是否有注入风险、是否有全表扫描
   - 确认 SQL 安全后再执行
3. **获取数据**（调用 database-query 规范）：
   - 先 `connect_db` 连接数据库
   - 用 `query` 工具执行 SELECT
4. **生成报告**：按 [template.md](template.md) 模板输出

## 注意事项

- SQL 中禁止出现无 WHERE 条件的 UPDATE / DELETE
- 数据量大时加 LIMIT，避免一次性拉取过多
- 报告数字保留 2 位小数，金额带单位
