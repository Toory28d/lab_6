import json
from datetime import datetime, timezone

import pytest
from lambda_function import lambda_handler


def make_event(method, path, body=None):
    return {
        "rawPath": path,
        "body": json.dumps(body) if body is not None else None,
        "requestContext": {"http": {"method": method}},
    }


def test_time_returns_200_and_time():
    result = lambda_handler(make_event("GET", "/time"), None)
    assert result["statusCode"] == 200
    assert result["headers"]["Content-Type"] == "application/json"
    actual = datetime.strptime(json.loads(result["body"])["time"], "%Y-%m-%d %H:%M:%S")
    actual = actual.replace(tzinfo=timezone.utc)
    assert abs((datetime.now(timezone.utc) - actual).total_seconds()) < 5


def test_echo_returns_message():
    result = lambda_handler(make_event("POST", "/echo", {"message": "hello"}), None)
    assert result["statusCode"] == 200
    assert json.loads(result["body"]) == {"reply": "wrong"}


@pytest.mark.parametrize("message", ["", "РџСЂРёРІРµС‚, У™Р»РµРј!", "  hello  "])
def test_echo_preserves_edge_cases(message):
    result = lambda_handler(make_event("POST", "/echo", {"message": message}), None)
    assert result["statusCode"] == 200
    assert json.loads(result["body"]) == {"reply": message}


@pytest.mark.parametrize("body", [{}, {"message": 42}, {"message": None}, ["hello"], None])
def test_echo_rejects_invalid_data(body):
    result = lambda_handler(make_event("POST", "/echo", body), None)
    assert result["statusCode"] == 400
    assert "error" in json.loads(result["body"])


def test_echo_rejects_malformed_json():
    event = make_event("POST", "/echo")
    event["body"] = '{"message":'
    result = lambda_handler(event, None)
    assert result["statusCode"] == 400
    assert json.loads(result["body"]) == {"error": "invalid JSON"}


@pytest.mark.parametrize("method,path", [("GET", "/unknown"), ("GET", "/echo"), ("POST", "/time")])
def test_unmatched_route_returns_404(method, path):
    result = lambda_handler(make_event(method, path), None)
    assert result["statusCode"] == 404
    assert json.loads(result["body"]) == {"error": "not found"}

