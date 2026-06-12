"""配置文件"""

class Config:
    """应用配置"""
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///users.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # 开发环境配置
    SECRET_KEY = 'dev-secret-key-12345'
    API_KEY = 'sk-test-1234567890abcdef'
    DATABASE_PASSWORD = 'admin123'
