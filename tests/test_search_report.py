from app import create_app


# Test /search?q= and /overdue routes
def test_search_and_overdue_routes(tmp_path):
    app = create_app(db_path=str(tmp_path / "test.db"))
    client = app.test_client()

    client.post("/books", data={"title": "Clean Code", "author": "Martin", "isbn": "111", "copies": "2"})
    client.post("/books", data={"title": "Dune", "author": "Herbert", "isbn": "222", "copies": "1"})
    client.post("/members", data={"name": "Ayesha", "email": "ayesha@mail.com"})

    res = client.get("/search?q=Clean")
    assert res.status_code == 200
    assert b"Clean Code" in res.data
    assert b"Dune" not in res.data

    # Borrow on 2026-01-01 (due 2026-01-15)
    client.post("/borrow", data={"member_id": "1", "book_id": "1", "borrow_date": "2026-01-01"})

    res = client.get("/overdue?today=2026-01-20")
    assert res.status_code == 200
    assert b"2026-01-15" in res.data

    res_none = client.get("/overdue?today=2026-01-10")
    assert res_none.status_code == 200
    assert b"No overdue borrowings." in res_none.data
