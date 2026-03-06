# 好坏代码对比示例

## 错误处理

❌ 差：
```python
try:
    result = db.query(sql)
except:
    print("error")
```

✅ 好：
```python
try:
    result = db.query(sql)
except DatabaseConnectionError as e:
    logger.error(f"数据库查询失败 sql={sql}, error={e}")
    raise
```

---

## 函数命名与职责

❌ 差：
```python
def handle(data):
    # 又验证又存储又发邮件
    if not data.get("email"):
        return False
    db.save(data)
    send_email(data["email"])
    return True
```

✅ 好：
```python
def validate_user_data(data: dict) -> bool:
    return bool(data.get("email"))

def create_user(data: dict) -> User:
    return db.save(data)

def notify_user(email: str) -> None:
    send_email(email)
```

---

## SQL 安全

❌ 差：
```python
sql = f"SELECT * FROM user WHERE id = {user_id}"
db.query(sql)
```

✅ 好：
```python
sql = "SELECT * FROM user WHERE id = %s"
db.query(sql, (user_id,))
```

---

## 避免 N+1 查询

❌ 差：
```python
orders = db.query("SELECT * FROM orders")
for order in orders:
    user = db.query(f"SELECT * FROM user WHERE id = {order.user_id}")
```

✅ 好：
```python
orders = db.query("SELECT o.*, u.name FROM orders o JOIN user u ON o.user_id = u.id")
```

---

## 硬编码问题

❌ 差：
```python
client = Client(api_key="sk-abc123xyz")
```

✅ 好：
```python
import os
client = Client(api_key=os.environ["OPENAI_API_KEY"])
```
