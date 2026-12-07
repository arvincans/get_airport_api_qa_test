import requests
from config.config import BASE_URL
from data.data import FAVORITE_DATA

def test_create_favorite_airport_berhasil(auth_headers):
    # Positif test case, POST /favorites menyimpan bandara favorit baru beserta catatan.
    payload = FAVORITE_DATA["create_valid"]

    response = requests.post(f"{BASE_URL}/favorites", headers=auth_headers, json=payload)
    assert response.status_code == 201

    data = response.json()["data"]
    try:
        assert data["type"] == "favorite"
        assert data["id"] is not None
        assert data["attributes"]["airport"]["iata"] == payload["airport_id"]
        assert data["attributes"]["note"] == payload["note"]
    finally:
        requests.delete(f"{BASE_URL}/favorites/{data['id']}", headers=auth_headers)

def test_create_favorite_airport_tanpa_note(auth_headers):
    # Positif test case, POST /favorites tanpa parameter opsional 'note'
    payload = FAVORITE_DATA["create_without_note"]

    response = requests.post(f"{BASE_URL}/favorites", headers=auth_headers, json=payload)
    assert response.status_code == 201

    data = response.json()["data"]
    try:
        assert data["attributes"]["airport"]["iata"] == payload["airport_id"]
        assert data["attributes"]["note"] in (None, "")
    finally:
        requests.delete(f"{BASE_URL}/favorites/{data['id']}", headers=auth_headers)

def test_create_favorite_airport_duplikat(auth_headers, created_favorite):
    # Negative test case, Menambahkan bandara yang sudah ada di daftar favorit
    iata_sudah_ada = created_favorite["attributes"]["airport"]["iata"]
    response = requests.post(
        f"{BASE_URL}/favorites",
        headers=auth_headers,
        json={"airport_id": iata_sudah_ada, "note": "Coba duplikat"},
    )
    assert response.status_code == 422, (
        f"Status diharapkan 422, tetapi mendapat {response.status_code}. "
    )

def test_create_favorite_airport_id_tidak_valid(auth_headers):
    # Negative test case, airport_id tidak valid
    response = requests.post(f"{BASE_URL}/favorites", headers=auth_headers, json=FAVORITE_DATA["invalid_airport"])
    assert response.status_code == 422, (
        f"Status diharapkan 422, tetapi mendapat {response.status_code}. "
    )

def test_create_favorite_airport_tanpa_airport_id(auth_headers):
    # Negative test case, Request tanpa airport_id
    response = requests.post(f"{BASE_URL}/favorites", headers=auth_headers, json={"note": "Catatan tanpa airport_id"})
    assert response.status_code == 422, (
        f"Status diharapkan 422, tetapi mendapat {response.status_code}. "
    )

def test_create_favorite_airport_id_kosong(auth_headers):
    # Negative test case, airport_id kosong
    response = requests.post(f"{BASE_URL}/favorites", headers=auth_headers, json={"airport_id": "", "note": "Kosong"})
    assert response.status_code == 422, (
        f"Status diharapkan 422, tetapi mendapat {response.status_code}. "
    )

def test_create_favorite_airport_body_kosong(auth_headers):
    # Negative test case, Body kosong
    response = requests.post(f"{BASE_URL}/favorites", headers=auth_headers, json={})
    assert response.status_code == 422, (
        f"Status diharapkan 422, tetapi mendapat {response.status_code}. "
    )

def test_create_favorite_airport_tanpa_header_auth():
    # Negative test case, POST /favorites tanpa header Authorization mengembalikan 401."""
    response = requests.post(f"{BASE_URL}/favorites", headers={}, json=FAVORITE_DATA["create_valid"])
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )

def test_create_favorite_airport_token_tidak_valid():
    # Negative test case, POST /favorites dengan token tidak valid mengembalikan 401."""
    response = requests.post(
        f"{BASE_URL}/favorites",
        headers={"Authorization": "Bearer token=token_palsu_tidak_valid"},
        json=FAVORITE_DATA["create_valid"],
    )
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )

def test_create_favorite_airport_format_header_salah():
    # Negative test case, POST /favorites dengan format header salah mengembalikan 401."""
    response = requests.post(
        f"{BASE_URL}/favorites",
        headers={"Authorization": "Bearer token_tanpa_prefix"},
        json=FAVORITE_DATA["create_valid"],
    )
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )

def test_create_favorite_airport_header_kosong():
    # Negative test case, POST /favorites dengan header Authorization kosong mengembalikan 401."""
    response = requests.post(
        f"{BASE_URL}/favorites",
        headers={"Authorization": ""},
        json=FAVORITE_DATA["create_valid"],
    )
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )
