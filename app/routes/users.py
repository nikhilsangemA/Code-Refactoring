from flask import Blueprint, request, jsonify
from app.services.user_service import (
    get_all_users, get_user_by_id, create_user,
    update_user, delete_user, search_users_by_name, login_user
)

user_bp = Blueprint('user', __name__)

@user_bp.route('/', methods=['GET'])
def health():
    return jsonify({"message": "API is running"}), 200

@user_bp.route('/users', methods=['GET'])
def get_users():
    return get_all_users()

@user_bp.route('/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    return get_user_by_id(user_id)

@user_bp.route('/users', methods=['POST'])
def create():
    data = request.get_json()
    return create_user(data)

@user_bp.route('/user/<int:user_id>', methods=['PUT'])
def update(user_id):
    data = request.get_json()
    return update_user(user_id, data)

@user_bp.route('/user/<int:user_id>', methods=['DELETE'])
def delete(user_id):
    return delete_user(user_id)

@user_bp.route('/search', methods=['GET'])
def search():
    name = request.args.get('name')
    return search_users_by_name(name)

@user_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    return login_user(data)