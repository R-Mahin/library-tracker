from app import create_app


# Test borrowing and late fee calculation through /borrow and /return routes
def test_borrow_and_return_late_fee_route(tmp_path):
    app = create_app(db_path=str(tmp_path / "test.db"))
    client = app.test_client()

    client.post("/books", data={"title": "Dune", "author": "Herbert", "isbn": "111", "copies": "1"})
    client.post("/members", data={"name": "Rahim", "email": "rahim@mail.com"})

    # Borrow on 2026-01-01 (due 2026-01-15)
    res = client.post(
        "/borrow",
        data={"member_id": "1", "book_id": "1", "borrow_date": "2026-01-01"},
        follow_redirects=True,
    )
    assert res.status_code == 200
    assert b"Due date: 2026-01-15" in res.data

    # Second borrow should fail because copies == 0
    res = client.post(
        "/borrow",
        data={"member_id": "1", "book_id": "1", "borrow_date": "2026-01-02"},
        follow_redirects=True,
    )
    assert b"No copies available" in res.data

    # Return 4 days late (2026-01-19) -> 4 * 2 = 8 taka
    res = client.post(
        "/return",
        data={"borrowing_id": "1", "return_date": "2026-01-19"},
        follow_redirects=True,
    )
    assert res.status_code == 200
    assert b"Late fee: 8 taka" in res.data
