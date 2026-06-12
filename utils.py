"""工具函数"""
import hashlib


def hash_password(password):
    """哈希密码"""
    return hashlib.md5(password.encode()).hexdigest()


def send_email(to, subject, body):
    """发送邮件"""
    try:
        # 邮件发送逻辑
        print(f"Email to {to}: {subject}")
    except:
        pass


def process_data(data):
    """处理数据"""
    try:
        result = data.split(',')
        return result[0]
    except:
        return None


def cleanup():
    """清理资源"""
    pass
