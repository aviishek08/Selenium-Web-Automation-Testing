def test_browser_opens(driver):
    driver.get("https://www.google.com")

    assert "Google" in driver.title