import threading
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from werkzeug.serving import make_server
from app import create_app


# End-to-end Selenium UI test: open home page, add a book, verify it appears
@pytest.mark.ui
def test_add_book_ui(tmp_path):
    app = create_app(db_path=str(tmp_path / "ui.db"))
    server = make_server("127.0.0.1", 0, app)
    port = server.server_port
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)

    try:
        driver.get(f"http://127.0.0.1:{port}/")
        driver.find_element(By.NAME, "title").send_keys("Refactoring")
        driver.find_element(By.NAME, "author").send_keys("Martin Fowler")
        driver.find_element(By.NAME, "isbn").send_keys("978-0201485677")
        copies_input = driver.find_element(By.NAME, "copies")
        copies_input.clear()
        copies_input.send_keys("4")
        driver.find_element(By.CSS_SELECTOR, "form[action='/books'] button").click()

        assert "Refactoring" in driver.page_source
        assert "Martin Fowler" in driver.page_source
    finally:
        driver.quit()
        server.shutdown()
