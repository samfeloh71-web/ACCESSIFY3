"""
REST API Routes
Member 3 Responsibility: Expose engine functions as JSON endpoints.
"""

from flask import Blueprint, request, jsonify
import sys
import os

# Allow imports from project root
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from engine.access_engine import (
    grant_access,
    validate_access,
    track_usage,
    renew_access,
    revoke_access,
    get_record,
)

routes_bp = Blueprint("routes", __name__)


@routes_bp.route("/grant-access", methods=["POST"])
def api_grant_access():
    """
    POST /grant-access
    Body: { user_id, resource_id, duration (optional), usage_limit (optional) }
    """
    data = request.get_json()
    user_id = data.get("user_id")
    resource_id = data.get("resource_id")
    duration = data.get("duration", 60 * 60 * 24 * 7)
    usage_limit = data.get("usage_limit")

    if not user_id or not resource_id:
        return jsonify({"error": "user_id and resource_id are required"}), 400

    record = grant_access(user_id, resource_id, duration, usage_limit)
    return jsonify({"success": True, "record": record.to_dict()}), 201


@routes_bp.route("/validate-access", methods=["GET"])
def api_validate_access():
    """
    GET /validate-access?user_id=...&resource_id=...
    Returns: { allowed: bool, state: str }
    """
    user_id = request.args.get("user_id")
    resource_id = request.args.get("resource_id")

    if not user_id or not resource_id:
        return jsonify({"error": "user_id and resource_id are required"}), 400

    result = validate_access(user_id, resource_id)
    return jsonify(result)


@routes_bp.route("/track-usage", methods=["POST"])
def api_track_usage():
    """
    POST /track-usage
    Body: { user_id, resource_id }
    """
    data = request.get_json()
    user_id = data.get("user_id")
    resource_id = data.get("resource_id")

    if not user_id or not resource_id:
        return jsonify({"error": "user_id and resource_id are required"}), 400

    result = track_usage(user_id, resource_id)
    return jsonify(result)


@routes_bp.route("/renew-access", methods=["POST"])
def api_renew_access():
    """
    POST /renew-access
    Body: { user_id, resource_id, extra_duration (optional), reset_usage (optional) }
    """
    data = request.get_json()
    user_id = data.get("user_id")
    resource_id = data.get("resource_id")
    extra_duration = data.get("extra_duration", 60 * 60 * 24 * 7)
    reset_usage = data.get("reset_usage", False)

    if not user_id or not resource_id:
        return jsonify({"error": "user_id and resource_id are required"}), 400

    result = renew_access(user_id, resource_id, extra_duration, reset_usage)
    return jsonify(result)


@routes_bp.route("/revoke-access", methods=["POST"])
def api_revoke_access():
    """
    POST /revoke-access
    Body: { user_id, resource_id }
    """
    data = request.get_json()
    user_id = data.get("user_id")
    resource_id = data.get("resource_id")

    if not user_id or not resource_id:
        return jsonify({"error": "user_id and resource_id are required"}), 400

    result = revoke_access(user_id, resource_id)
    return jsonify(result)


@routes_bp.route("/record", methods=["GET"])
def api_get_record():
    """
    GET /record?user_id=...&resource_id=...
    Returns full access record.
    """
    user_id = request.args.get("user_id")
    resource_id = request.args.get("resource_id")

    if not user_id or not resource_id:
        return jsonify({"error": "user_id and resource_id are required"}), 400

    record = get_record(user_id, resource_id)
    if not record:
        return jsonify({"error": "Record not found"}), 404

    return jsonify(record.to_dict())
