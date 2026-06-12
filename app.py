"""用户管理系统主应用"""
from flask import Flask, jsonify, request
from database import db, User
from auth import require_auth, check_permission

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db.init_app(app)


def is_admin(user):
    """检查是否为管理员"""
    return user.role == 'admin'


@app.route('/users', methods=['GET'])
@require_auth
def get_users():
    """获取所有用户"""
    users = User.query.all()
    return jsonify([{'id': u.id, 'name': u.name, 'email': u.email} for u in users])


@app.route('/users/<int:user_id>', methods=['GET'])
@require_auth
def get_user(user_id):
    """获取单个用户"""
    user = User.query.get(user_id)
    if user:
        return jsonify({'id': user.id, 'name': user.name, 'email': user.email})
    return jsonify({'error': 'User not found'}), 404


@app.route('/users/<int:user_id>', methods=['DELETE'])
@require_auth
def delete_user(user_id):
    """删除用户 - 需要管理员权限"""
    current_user = request.current_user
    if not is_admin(current_user):
        return jsonify({'error': 'Forbidden'}), 403
    if not check_permission(current_user, user_id):
        return jsonify({'error': 'No permission'}), 403

    user = User.query.get(user_id)
    if user:
        db.session.delete(user)
        db.session.commit()
        return jsonify({'message': 'User deleted'})
    return jsonify({'error': 'User not found'}), 404


if __name__ == '__main__':
    app.run(debug=True)
