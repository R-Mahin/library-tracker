from app import create_app


# Test GET and POST on /books using Flask test client
def test_books_get_and_post(tmp_path):
    db_file = str(tmp_path / "test.db")
    app = create_app(db_path=db_file)
    client = app.test_client()

    res = client.get("/books")
    assert res.status_code == 200
    assert b"No books yet." in res.data

    res = client.post(
        "/books",
        data={"title": "Clean Code", "author": "Robert Martin", "isbn": "978-013", "copies": "3"},
        follow_redirects=True,
    )
    assert res.status_code == 200
    assert b"Clean Code" in res.data
    assert b"Robert Martin" in res.data
