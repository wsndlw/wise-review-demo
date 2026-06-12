"""
0001_add_user_auth.sql

数据库迁移脚本：添加用户认证字段
"""

-- 添加 password 字段
ALTER TABLE users ADD COLUMN password VARCHAR(200) NOT NULL DEFAULT '';

-- 添加 role 字段
ALTER TABLE users ADD COLUMN role VARCHAR(50) DEFAULT 'user';

-- 添加创建时间字段
ALTER TABLE users ADD COLUMN created_at DATETIME DEFAULT CURRENT_TIMESTAMP;

-- 删除旧的索引
DROP INDEX IF EXISTS idx_user_email;

-- 重建索引
CREATE INDEX idx_user_email ON users(email);
