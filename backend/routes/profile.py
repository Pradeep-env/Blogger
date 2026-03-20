from flask import Blueprint,  request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import User, db, Profile

profile_bp = Blueprint('profile', __name__, url_prefix='/api/v1')

@profile_bp.route('/profile', methods=['GET'])
@jwt_required()
def user_profile():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)

        if not user:
            return jsonify({'message': 'User not found'}), 404

        profile = user.profile
        data = {
            "name": user.name,
            "email": user.email,
            "dob": profile.dob.isoformat() if profile.dob else None,
            "topics": profile.topics,
            "gender": profile.gender,
            "slack_url": profile.slack_webhook_url,
            "hashnode_api": profile.hashnode_api,
            "substack_api": profile.substack_api
        }

        return jsonify(data), 200
    except Exception as e:
        return jsonify({'message': f'Failed to fetch profile: {str(e)}'}), 500

@profile_bp.route('/profile/update', methods=['PATCH'])
@jwt_required()
def update_profile():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        profile = user.profile

        data = request.json

        if 'topics' in data:
            profile.topics = data['topics']
        if 'gender' in data:
            profile.gender = data['gender']
        if 'slack_webhook_url' in data:
            profile.slack_webhook_url = data['slack_webhook_url']
        if 'hashnode_api' in data:
            profile.hashnode_api = data['hashnode_api']
        if 'substack_api' in data:
            profile.substack_api = data['substack_api']

        db.session.commit()
        return jsonify({"message": "Profile updated successfully"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Update failed: {str(e)}'}), 500
