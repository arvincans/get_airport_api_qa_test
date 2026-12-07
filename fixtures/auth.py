import pytest
import requests
from config.config import BASE_URL
from data.data import FAVORITE_DATA, LOGIN_DATA, VALID_EMAIL, VALID_PASSWORD

@pytest.fixture(scope="session")
def token():
    # Mengambil API token
    user = LOGIN_DATA["valid_user"]
    response = requests.post(f"{BASE_URL}/tokens", data=user)
    assert response.status_code == 200

    json_response = response.json()
    assert json_response["token"] is not None
    print(response.status_code)
    print(response.text)

    return json_response["token"]

@pytest.fixture(scope="session")
def auth_headers(token):
    # Header Authorization
    return {"Authorization": f"Bearer token={token}"}

def assert_pagination_links(body):
    assert "links" in body, f"Key 'links' tidak ditemukan pada response: {body}"
    links = body["links"]
    for key in ("first", "last", "next", "prev", "self"):
        assert key in links, f"Key pagination '{key}' tidak ditemukan di links: {links}"

@pytest.fixture
def created_favorite(auth_headers):
    # Membuat 1 favorite airport sementara sebelum test berjalan,
    # lalu otomatis menghapusnya saat teardown agar tidak mengganggu test lain.
    payload = FAVORITE_DATA["fixture_default"]

    response = requests.post(
        f"{BASE_URL}/favorites",
        headers=auth_headers,
        json=payload,
    )
    # Jika ternyata sudah ada sisa data sebelumnya (422), hapus dulu lalu buat ulang
    if response.status_code == 422:
        resp = requests.get(f"{BASE_URL}/favorites", headers=auth_headers)
        if resp.status_code == 200:
            for item in resp.json().get("data", []):
                if item.get("attributes", {}).get("airport", {}).get("iata") == payload["airport_id"]:
                    requests.delete(f"{BASE_URL}/favorites/{item['id']}", headers=auth_headers)
        response = requests.post(
            f"{BASE_URL}/favorites",
            headers=auth_headers,
            json=payload,
        )

    assert response.status_code == 201, (
        f"Gagal membuat fixture favorite: {response.status_code} - {response.text}"
    )
    favorite_data = response.json()["data"]

    yield favorite_data

    # Teardown: hapus kembali data favorite yang dibuat
    requests.delete(f"{BASE_URL}/favorites/{favorite_data['id']}", headers=auth_headers)
