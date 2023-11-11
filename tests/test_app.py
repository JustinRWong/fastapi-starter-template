"""
Tests for the Fast API app
"""

def test_get_healthcheck(test_app):
    """
    Test case for getting the / endpoint.
    """
    response = test_app.get("/")
    response_json = response.json()

    assert response.status_code == 200
    assert response_json["status"] == "Healthy"
    assert response_json["message"] == "Healthcheck looks good. Content is purposely blank."


def test_get_docs(test_app):
    """
    Test case for getting the /docs endpoint.
    """
    response = test_app.get("/docs")
    assert response.status_code == 200
