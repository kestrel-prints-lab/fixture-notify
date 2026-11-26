"""Business logic of notifications. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

from kestrel_commons.money import to_minor_units

from . import clients, store


def send_message(body: dict) -> dict:
    key = str(body.get("id", "message-001"))
    record = {"id": key}
    record["amount"] = to_minor_units(body.get("amount", "1.00"))
    record["send_email"] = clients.send_email({"ref": key, **body})
    record["send_sms"] = clients.send_sms({"ref": key, **body})
    store.save_message(key, record)
    return record


def get_message(message_id: str) -> dict:
    record = store.get_message(message_id) or {"id": message_id}
    return record


def list_templates() -> dict:
    key = "all"
    record = {"id": key}
    record["items"] = store.list_message_records()
    return record
