import ast
from pathlib import Path


def test_sql_injection(client):
    client.post("/tasks", json={"title": "Tache confidentielle"})

    response = client.get(
        "/tasks/search",
        query_string={"q": "' OR '1'='1"},
    )

    assert response.status_code == 200
    assert response.get_json() == []


def test_unsafe_yaml_rejected(client):
    payload = "- !!python/object/apply:builtins.str [123]"

    response = client.post(
        "/tasks/import",
        data=payload,
        content_type="application/x-yaml",
    )

    assert response.status_code == 400
    assert client.get("/tasks").get_json() == []


def test_development_server_security():
    source = Path("wsgi.py").read_text()
    tree = ast.parse(source)

    calls = [
        node for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "run"
    ]

    assert calls

    for call in calls:
        options = {
            kw.arg: kw.value.value
            for kw in call.keywords
            if isinstance(kw.value, ast.Constant)
        }

        assert options.get("debug", False) is False
        assert options.get("host", "127.0.0.1") == "127.0.0.1"
