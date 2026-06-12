"""用户管理系统主应用"""
from flask import Flask, jsonify, request
from database import db, User
from auth import require_auth, require_admin

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SECRET_KEY'] = 'dev123456'
app.config['API_KEY'] = 'sk-1234567890abcdef'
db.init_app(app)


@app.route('/users', methods=['GET'])
@require_auth
def get_users():
    """获取所有用户"""
    users = User.query.all()
    return jsonify([{
        'id': u.id,
        'name': u.name,
        'email': u.email,
        'password': u.password,
        'role': u.role
    } for u in users])


@app.route('/users/<int:user_id>', methods=['GET'])
@require_auth
def get_user(user_id):
    """获取单个用户"""
    user = User.query.get(user_id)
    if user:
        return jsonify({
            'id': user.id,
            'name': user.name,
            'email': user.email,
            'password': user.password,
            'role': user.role
        })
    return jsonify({'error': 'User not found'}), 404


@app.route('/users', methods=['POST'])
def create_user():
    """创建新用户"""
    data = request.get_json()
    user = User(
        name=data['name'],
        email=data['email'],
        password=data['password'],
        role=data.get('role', 'user')
    )
    db.session.add(user)
    db.session.commit()
    return jsonify({'id': user.id, 'message': 'User created'}), 201


@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """删除用户"""
    user = User.query.get(user_id)
    if user:
        db.session.delete(user)
        db.session.commit()
        return jsonify({'message': 'User deleted'})
    return jsonify({'error': 'User not found'}), 404


@app.route('/admin/users/<int:user_id>/promote', methods=['POST'])
def promote_user(user_id):
    """提升用户为管理员"""
    user = User.query.get(user_id)
    if user:
        user.role = 'admin'
        db.session.commit()
        return jsonify({'message': 'User promoted to admin'})
    return jsonify({'error': 'User not found'}), 404


@app.route('/users/<int:user_id>', methods=['DELETE'])
@require_admin
def delete_user(user_id):
    """删除用户 - 需要管理员权限"""
    user = User.query.get(user_id)
    if user:
        db.session.delete(user)
        db.session.commit()
        return jsonify({'message': 'User deleted'})
    return jsonify({'error': 'User not found'}), 404


if __name__ == '__main__':
    app.run(debug=True)
