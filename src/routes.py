from flask import Blueprint, jsonify, request
from . import database
from .models import charge_points

api = Blueprint('api', __name__)

@api.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy"}), 200

@api.route('/charge_points', methods=['GET'])
def list_charge_points():
    return jsonify([cp.to_dict() for cp in charge_points.values()]), 200

@api.route('/messages', methods=['GET'])
def get_messages():
    limit = int(request.args.get('limit', 100))
    msgs = database.get_messages(limit)
    for m in msgs:
        m["_id"] = str(m["_id"])
    return jsonify(msgs), 200
