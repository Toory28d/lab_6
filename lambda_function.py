"""Stateless HTTP function for Lab 6 (Lambda payload format v2)."""
import json
from datetime import datetime, timezone


def response(status, payload):
    return {
        "statusCode": status,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(payload, ensure_ascii=False),
    }


def lambda_handler(event, context):
    http = event.get("requestContext", {}).get("http", {})
    method = http.get("method")
    path = event.get("rawPath")

    if method == "GET" and path == "/time":
        now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
        return response(200, {"time": now})

    if method == "POST" and path == "/echo":
        try:
            data = json.loads(event.get("body") or "{}")
        except (json.JSONDecodeError, TypeError):
            return response(400, {"error": "invalid JSON"})
        if not isinstance(data, dict) or not isinstance(data.get("message"), str):
            return response(400, {"error": "message must be a string"})
        return response(200, {"reply": data["message"]})

    return response(404, {"error": "not found"})
