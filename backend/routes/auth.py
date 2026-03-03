from flask import Blueprint, request, jsonify, make_response
from flask_jwt_extended import create_access_token, set_access_cookies, jwt_required, unset_jwt_cookies, get_jwt_identity
from sqlalchemy.exc import SQLAlchemyError
from models import db, User, Profile

auth_bp = Blueprint("auth", __name__, url_prefix="/api/v1")


@auth_bp.route("/register", methods=["POST"])
def register():
    try:
        data = request.json
        name = data["name"]
        email = data["email"]
        password = data["password"]
        if not name or not email or not password:
            return jsonify({"message": "missing values"}), 400

        user = User.query.filter(User.email == email).first()
        if user:
            return jsonify({"message": "email already registred"}), 400

        user = User(
         name = name,
         email = email
        )
        user.set_password(password)

        db.session.add(user)
        db.session.flush()

        profile = Profile(
        user_id = user.id,
        dob = '01-01-2000',
        gender = 'null',
        topics = '{"1": "Politics", "2", "Tech"}'
        )
        db.session.add(profile)
        db.session.commit()

        access_token = create_access_token(identity=user.id)

        response = make_response(jsonify({
            "message": "User registered successfully"
        }), 201)

        set_access_cookies(response, access_token)
        return response

    except ValueError as e:
        return jsonify({"message": str(e)}), 400

    except SQLAlchemyError as e:
        db.session.rollback()
        return jsonify({"message": "Database error"+str(e)}), 500


@auth_bp.route("/login", methods=["POST"])
def login():
    try:
        data = request.json
        email = data["email"]
        password = data["password"]
        if not email or not password:
          return jsonify({"message": "missing values"}), 400

        user = User.query.filter(User.email == email).first()
        if not user:
            return jsonify({"message": "invalid credentials"}), 400
        if not user.check_password(password):
            return jsonify({"message": "invalid credentials"}), 400
        access_token = create_access_token(identity=user.id)

        response = make_response(jsonify({
            "message": "Login successful"
        }), 200)

        set_access_cookies(response, access_token)
        return response

    except ValueError as e:
        return jsonify({"message": str(e)}), 401

    except Exception as e:
        print(e)
        return jsonify({"message": "Login failed"}), 500

@auth_bp.route('/logout', methods=['POST'])
@jwt_required()
def logout():
    response = make_response(jsonify({'message': 'Logout successful'}), 200)
    unset_jwt_cookies(response)
    return response

@auth_bp.route('/state', methods=['GET'],  strict_slashes=False)
@jwt_required()
def state():
  jwt = get_jwt_identity()
  user = User.query.get(jwt)
  if not user:
   return jsonify({"message": "invalid user", "success": False}), 401

  return jsonify({"message": "user logged in", "success": True}), 200
 
