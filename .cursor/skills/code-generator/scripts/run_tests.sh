#!/bin/bash
# 运行测试并输出结果
# 用法: bash .cursor/skills/code-generator/scripts/run_tests.sh

cd "$(dirname "$0")/../../.." || exit 1

echo "===== 运行测试 ====="
cd output && ../.venv/bin/python -m pytest test_solution.py -v 2>&1; cd ..
EXIT_CODE=$?

if [ $EXIT_CODE -eq 0 ]; then
    echo ""
    echo "✅ 所有测试通过"
else
    echo ""
    echo "❌ 测试失败，请检查错误信息"
fi

exit $EXIT_CODE
