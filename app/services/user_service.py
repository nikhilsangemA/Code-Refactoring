from flask import jsonify
from app.models.user import User
from app.db.session import db_session
from app.utils.security import hash_password, verify_password
from sqlalchemy.exc import SQLAlchemyError


def get_all_users():
    users = db_session.query(User).all()
    return jsonify([user.to_dict() for user in users])

def get_user_by_id(user_id):
    user = db_session.query(User).get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user.to_dict())

def create_user(data):
    try:
        password = hash_password(data['password'])
        user = User(name=data['name'], email=data['email'], password=password)
        db_session.add(user)
        db_session.commit()
        return jsonify(user.to_dict()), 201
    except SQLAlchemyError as e:
        db_session.rollback()
        return jsonify({"error": str(e)}), 500

def update_user(user_id, data):
    user = db_session.query(User).get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    user.name = data.get('name', user.name)
    user.email = data.get('email', user.email)
    if 'password' in data:
        user.password = hash_password(data['password'])
    db_session.commit()
    return jsonify(user.to_dict())

def delete_user(user_id):
    user = db_session.query(User).get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    db_session.delete(user)
    db_session.commit()
    return jsonify({"message": "User deleted"})

def search_users_by_name(name):
    users = db_session.query(User).filter(User.name.like(f"%{name}%")).all()
    return jsonify([user.to_dict() for user in users])

def login_user(data):
    user = db_session.query(User).filter_by(email=data['email']).first()
    if user and verify_password(data['password'], user.password):
        return jsonify({"message": "Login successful"})
    return jsonify({"error": "Invalid credentials"}), 401
