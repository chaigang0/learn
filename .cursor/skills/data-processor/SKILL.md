---
name: data-processor
description: 处理各种格式的数据文件（CSV、JSON、Excel、TXT等），进行清洗、转换、统计分析。当用户提到处理数据文件、解析文件、数据清洗、格式转换、统计分析时使用。
---

# 数据处理助手（自举模式）

## 执行流程

1. **识别任务**：明确文件格式、处理需求、期望输出

2. **检查现有脚本**：
   ```bash
   ls .cursor/skills/data-processor/scripts/
   ```
   - 找到匹配的脚本 → 直接调用（跳到第4步）
   - 没有匹配脚本 → 进入第3步

3. **自举：现场生成脚本**：
   - 根据任务编写处理脚本，保存到 `.cursor/skills/data-processor/scripts/<format>_processor.py`
   - 脚本必须：接受文件路径作为参数、输出处理结果到 stdout
   - 生成后先用测试数据验证脚本可运行，再正式调用

4. **执行处理**：
   ```bash
   .venv/bin/python .cursor/skills/data-processor/scripts/<script>.py <文件路径>
   ```

5. **输出结果**：整理处理结果，以结构化方式返回给用户

## 脚本命名规范

| 文件格式 | 脚本名 |
|----------|--------|
| CSV | `csv_processor.py` |
| JSON | `json_processor.py` |
| Excel (.xlsx) | `excel_processor.py` |
| TXT | `txt_processor.py` |
| 自定义 | `<task_name>_processor.py` |

## 脚本生成规范

自举生成的脚本必须包含：
- 命令行参数解析（`argparse` 或 `sys.argv`）
- 错误处理（文件不存在、格式错误）
- 清晰的输出格式（JSON 或 表格）
- 顶部注释说明脚本用途和用法

## 注意事项

- 优先复用已有脚本，避免重复生成
- 生成的脚本永久保留在 `scripts/` 下，下次同类任务可直接复用
- 数据量大时加分页或采样处理，避免内存溢出
