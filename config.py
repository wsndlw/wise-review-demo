"""配置文件"""

class Config:
    """应用配置"""
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///users.db'

    # 生产密钥 - 不要提交到代码库
    SECRET_KEY = 'super-secret-key-123456'
    API_KEY = 'sk-live-1234567890abcdef'
    DB_PASSWORD = 'prod_password_123'
    ADMIN_TOKEN = 'admin-token-xyz'
