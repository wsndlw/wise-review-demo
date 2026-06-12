"""
0001_add_user_fields.sql

数据库迁移：添加认证相关字段
"""

-- 添加密码字段
ALTER TABLE users ADD COLUMN password VARCHAR(200) NOT NULL DEFAULT '';

-- 添加角色字段
ALTER TABLE users ADD COLUMN role VARCHAR(50) DEFAULT 'user';

-- 添加时间戳
ALTER TABLE users ADD COLUMN created_at DATETIME DEFAULT CURRENT_TIMESTAMP;

-- 删除旧索引重建
DROP INDEX IF EXISTS idx_user_email;
CREATE INDEX idx_user_email ON users(email);

-- 修改列定义
ALTER TABLE users ALTER COLUMN name TYPE VARCHAR(200);

-- 删除不用的列
DROP COLUMN IF EXISTS old_field;
