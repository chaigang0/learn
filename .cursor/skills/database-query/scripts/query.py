#!/usr/bin/env python3
"""
数据库查询脚本
用法:
  python scripts/query.py "SELECT * FROM user LIMIT 5"
  python scripts/query.py "INSERT INTO cost(name, cost) VALUES('test', 9.99)"
  python scripts/query.py "UPDATE cost SET cost=1.00 WHERE name='test'"
  python scripts/query.py "DELETE FROM cost WHERE name='test'"
"""

import sys
import json
import pymysql
from pymysql.cursors import DictCursor

DB_CONFIG = {
    "host": "127.0.0.1",
    "user": "root",
    "password": "123456",
    "database": "ceshi",
    "charset": "utf8mb4",
    "cursorclass": DictCursor,
}


def run(sql: str):
    conn = pymysql.connect(**DB_CONFIG)
    try:
        with conn.cursor() as cur:
            cur.execute(sql)
            sql_type = sql.strip().upper().split()[0]

            if sql_type == "SELECT" or sql_type == "SHOW" or sql_type == "DESCRIBE":
                rows = cur.fetchall()
                print(json.dumps(rows, ensure_ascii=False, default=str, indent=2))
            else:
                conn.commit()
                print(json.dumps({
                    "status": "ok",
                    "affected_rows": cur.rowcount,
                    "last_insert_id": cur.lastrowid
                }, ensure_ascii=False))
    finally:
        conn.close()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python scripts/query.py \"<SQL语句>\"")
        sys.exit(1)
    run(sys.argv[1])
