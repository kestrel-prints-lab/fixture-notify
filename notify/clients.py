"""Outbound HTTP calls made by notifications. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

import requests

SEND_EMAIL_BASE = "https://api.example.com"
SEND_SMS_BASE = "https://api.example.com"


def send_email(payload: dict) -> dict:
    resp = requests.post(f"{SEND_EMAIL_BASE}/v1/email", json=payload, timeout=5)
    return resp.json()


def send_sms(payload: dict) -> dict:
    resp = requests.post(f"{SEND_SMS_BASE}/v1/sms", json=payload, timeout=5)
    return resp.json()
