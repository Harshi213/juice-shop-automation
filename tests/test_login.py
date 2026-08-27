from config.config_loader import get_credentials


# Verify that the session is already logged in.
def test_login(driver, base_url):
    creds = get_credentials()

    # The login_once fixture in conftest.py already logs in.
    # Verify that the authenticated session is active.
    assert "Your Basket" in driver.page_source or "Login" not in driver.page_source