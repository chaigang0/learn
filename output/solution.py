def fibonacci(n: int) -> int:
    """
    计算第 n 个斐波那契数（从 0 开始）
    fibonacci(0) = 0
    fibonacci(1) = 1
    fibonacci(n) = fibonacci(n-1) + fibonacci(n-2)

    :param n: 非负整数
    :return: 第 n 个斐波那契数
    :raises ValueError: n 为负数时抛出
    :raises TypeError: n 不是整数时抛出
    """
    if not isinstance(n, int):
        raise TypeError(f"n 必须是整数，当前类型：{type(n).__name__}")
    if n < 0:
        raise ValueError(f"n 必须是非负整数，当前值：{n}")
    if n == 0:
        return 0
    if n == 1:
        return 1

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
