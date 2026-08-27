import requests

from config.config_loader import get_credentials


API_LOGIN_PATH = "/rest/user/login"
API_CARDS_PATH = "/api/Cards"


def test_add_card_api(driver, unique_card, base_url):
    creds = get_credentials()

    # Login directly through the Juice Shop API
    login_url = base_url.rstrip("/") + API_LOGIN_PATH

    login_response = requests.post(
        login_url,
        json={
            "email": creds["email"],
            "password": creds["password"]
        },
        timeout=10
    )

    assert login_response.status_code == 200, (
        f"API login failed: "
        f"{login_response.status_code} {login_response.text}"
    )

    login_data = login_response.json()

    # Juice Shop returns the JWT as authentication.token
    token = login_data.get("authentication", {}).get("token")

    assert token, f"Authentication token not found: {login_data}"

    payload = {
        "fullName": unique_card["card_name"],
        "cardNum": unique_card["card_number"],
        "expMonth": str(unique_card["month"]),
        "expYear": str(unique_card["year"])
    }

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    response = requests.post(
        base_url.rstrip("/") + API_CARDS_PATH,
        json=payload,
        headers=headers,
        timeout=10
    )

    assert response.status_code in (200, 201), (
        f"API create failed: "
        f"{response.status_code} {response.text}"
    )