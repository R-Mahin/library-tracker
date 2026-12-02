from app import create_app


# Test GET and POST on /members using Flask test client
def test_members_get_and_post(tmp_path):
    app = create_app(db_path=str(tmp_path / "test.db"))
    client = app.test_client()

    res = client.get("/members")
    assert res.status_code == 200
    assert b"No members registered." in res.data

    res = client.post(
        "/members",
        data={"name": "Ayesha", "email": "ayesha@mail.com"},
        follow_redirects=True,
    )
    assert res.status_code == 200
    assert b"Ayesha" in res.data
    assert b"ayesha@mail.com" in res.data
