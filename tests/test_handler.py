import json

from app.handler import lambda_handler


def test_default_name():
    body = json.loads(lambda_handler({}, None)["body"])
    assert body["message"] == "Hello, world!"


def test_custom_name():
    body = json.loads(lambda_handler({"name": "Spring"}, None)["body"])
    assert body["message"] == "Hello, Spring!"
