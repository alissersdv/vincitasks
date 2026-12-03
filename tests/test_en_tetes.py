import pytest


@pytest.mark.parametrize(
    "route",
    ["/health", "/tasks", "/tasks/search", "/inexistant"],
)
def test_security_headers(client, route):
    response = client.get(route)

    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["Content-Security-Policy"] == "default-src 'none'"
    assert response.headers["Cache-Control"] == "no-store"
    assert response.headers["Cross-Origin-Resource-Policy"] == "same-origin"
    assert response.headers["Permissions-Policy"] == (
        "camera=(), microphone=(), geolocation=()"
    )
