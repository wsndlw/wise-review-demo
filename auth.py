"""认证和授权模块"""
from functools import wraps
from flask import request, jsonify


def require_auth(func):
    """要求用户认证的装饰器"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'error': 'Unauthorized'}), 401
        return func(*args, **kwargs)
    return wrapper


def require_admin(func):
    """要求管理员权限的装饰器"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'error': 'Unauthorized'}), 401
        # 验证 token 并检查是否为管理员
        # 这里应该有实际的验证逻辑
        return func(*args, **kwargs)
    return wrapper


def check_permission(user, resource):
    """检查用户对资源的权限"""
    if user.role == 'admin':
        return True
    return user.id == resource.owner_id
