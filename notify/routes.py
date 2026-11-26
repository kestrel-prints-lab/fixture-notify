"""HTTP routes of notifications. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

from flask import Blueprint, jsonify, request

from . import service

bp = Blueprint("notifications", __name__)


@bp.post("/messages")
def send_message():
    body = request.get_json(silent=True) or {}
    result = service.send_message(body)
    return jsonify(result)


@bp.get("/messages/<message_id>")
def get_message(message_id: str):
    result = service.get_message(message_id)
    return jsonify(result)


@bp.get("/templates")
def list_templates():
    result = service.list_templates()
    return jsonify(result)
