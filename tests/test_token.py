import requests
from config.config import BASE_URL
from data.data import LOGIN_DATA

def test_post_token_dengan_data_valid():
    # Positive: POST /tokens dengan email & password valid via request body mengembalikan token.
    payload = LOGIN_DATA["valid_user"]
    response = requests.post(f"{BASE_URL}/tokens", data=payload)
    assert response.status_code == 200

    body = response.json()
    assert "token" in body
    assert isinstance(body["token"], str) and len(body["token"]) > 0

def test_post_token_email_tidak_terdaftar():
    # Negative test case, invalid email
    response = requests.post(f"{BASE_URL}/tokens", data=LOGIN_DATA["invalid_email"])
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )

def test_post_token_password_salah():
    # Negative test case, Password salah
    response = requests.post(f"{BASE_URL}/tokens", data=LOGIN_DATA["invalid_password"])
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )

def test_post_token_format_email_salah():
    # Negative test case, Format email tidak valid
    response = requests.post(f"{BASE_URL}/tokens", data=LOGIN_DATA["invalid_email_format"])
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )

def test_post_token_kredensial_kosong():
    # Negative test case, Email dan password kosong
    response = requests.post(f"{BASE_URL}/tokens", data=LOGIN_DATA["empty_credentials"])
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )

def test_post_token_tanpa_password():
    # Negative test case, Request tanpa password
    response = requests.post(f"{BASE_URL}/tokens", data={"email": LOGIN_DATA["valid_user"]["email"]})
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )

def test_post_token_tanpa_email():
    # Negative test case, Request tanpa email
    response = requests.post(f"{BASE_URL}/tokens", data={"password": LOGIN_DATA["valid_user"]["password"]})
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )

def test_post_token_body_kosong():
    # Negative test case, Request body kosong
    response = requests.post(f"{BASE_URL}/tokens", data={})
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )
