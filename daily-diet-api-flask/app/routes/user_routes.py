from flask import Blueprint, request, jsonify
from flask_login import login_user, logout_user, login_required, current_user
from app import db, bcrypt
from app.models import User

user_bp = Blueprint('users', __name__)


@user_bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json() or {}

    name = data.get('name')
    email = data.get('email')
    password = data.get('password')

    if not name or not email or not password:
        return jsonify({'error': 'name, email e password são obrigatórios'}), 400

    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        return jsonify({'error': 'E-mail já cadastrado'}), 409

    password_hash = bcrypt.generate_password_hash(password).decode('utf-8')

    user = User(name=name, email=email, password=password_hash)
    db.session.add(user)
    db.session.commit()

    return jsonify({
        'message': 'Usuário criado com sucesso',
        'user': user.to_dict()
    }), 201


@user_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}

    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({'error': 'email e password são obrigatórios'}), 400

    user = User.query.filter_by(email=email).first()

    if not user or not bcrypt.check_password_hash(user.password, password):
        return jsonify({'error': 'Credenciais inválidas'}), 401

    login_user(user)

    return jsonify({
        'message': 'Login realizado com sucesso',
        'user': user.to_dict()
    }), 200


@user_bp.route('/logout', methods=['POST'])
@login_required
def logout():
    logout_user()
    return jsonify({'message': 'Logout realizado com sucesso'}), 200


@user_bp.route('/me', methods=['GET'])
@login_required
def profile():
    return jsonify({'user': current_user.to_dict()}), 200
