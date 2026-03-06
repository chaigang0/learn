# ceshi 数据库表结构

## 主要表说明

### user（用户表）
| 字段 | 类型 | 说明 |
|------|------|------|
| id | varchar(50) | 主键 |
| mobile_number | varchar(100) | 手机号（加密） |
| mobile_number_h0 | varchar(100) | 手机号哈希 |
| ic_number | varchar(100) | 身份证号（加密） |
| data_consent | tinyint(1) | 数据授权 |
| mobile_number_hashed | varchar(100) | 手机号哈希值 |
| ic_number_hashed | varchar(100) | 身份证哈希值 |
| create_timestamp | timestamp(3) | 创建时间 |
| update_timestamp | timestamp(3) | 更新时间 |
| mobile_number_raw | varchar(32) | 手机号原文（虚拟列） |

### cost（费用表）
| 字段 | 类型 | 说明 |
|------|------|------|
| name | varchar(2000) | 名称 |
| cost | decimal(40,20) | 费用金额 |

### push_token（推送令牌表）
| 字段 | 类型 | 说明 |
|------|------|------|
| id | bigint | 主键（自增） |
| token | varchar(128) | 推送 token |
| app_id | varchar(128) | 应用 ID |
| deleted | tinyint(1) | 是否删除 |

## 所有表列表
advance_bundled_service_batch, all_user_grants, c, cost, cost1,
facility_record, flux_variable_config, innodb_lock_monitor,
kpi_collector_repaid_track_hourly, naire_assisnment, push_token,
sbtest1, t, t1, t1_0807, t2, t2_0807, t3, user, user_grants
