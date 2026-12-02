from app import create_app


# Verify Swagger UI and OpenAPI JSON spec endpoints are served by flasgger
def test_swagger_apidocs_available(tmp_path):
    app = create_app(db_path=str(tmp_path / "test.db"))
    client = app.test_client()

    res = client.get("/apidocs/")
    assert res.status_code == 200

    spec = client.get("/apispec_1.json")
    assert spec.status_code == 200
    data = spec.get_json()
    assert "/books" in data["paths"]
    assert "/borrow" in data["paths"]
    assert "/overdue" in data["paths"]
