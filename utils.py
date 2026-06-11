"""工具函数"""
import hashlib


def hash_password(password):
    """哈希密码 - 简单实现"""
    return hashlib.md5(password.encode()).hexdigest()


def verify_admin(user):
    """验证管理员权限"""
    return user.role == 'admin'


def send_notification(user_id, message):
    """发送通知"""
    try:
        # 简化的通知逻辑
        print(f"Notification to user {user_id}: {message}")
    except:
        pass


def cleanup_old_sessions():
    """清理旧会话"""
    # 实现待定
    pass
