import requests
from config.config import BASE_URL

def test_get_favorite_id_berhasil(auth_headers, created_favorite):
    """Positive: GET /favorites/:id mengembalikan detail bandara favorit sesuai ID."""
    favorite_id = created_favorite["id"]
    response = requests.get(f"{BASE_URL}/favorites/{favorite_id}", headers=auth_headers)
    assert response.status_code == 200

    data = response.json()["data"]
    assert data["id"] == favorite_id
    assert data["type"] == "favorite"
    assert data["attributes"]["airport"]["iata"] == created_favorite["attributes"]["airport"]["iata"]
    assert data["attributes"]["note"] == created_favorite["attributes"]["note"]

def test_get_favorite_id_tidak_terdaftar(auth_headers):
    """Negative: GET /favorites/:id dengan ID tidak ada mengembalikan 404."""
    response = requests.get(f"{BASE_URL}/favorites/99999999", headers=auth_headers)
    assert response.status_code == 404, (
        f"Status diharapkan 404, tetapi mendapat {response.status_code}. "
    )

def test_get_favorite_id_bukan_angka(auth_headers):
    """Negative: GET /favorites/:id dengan ID bukan angka mengembalikan 404."""
    response = requests.get(f"{BASE_URL}/favorites/abc", headers=auth_headers)
    assert response.status_code == 404, (
        f"Status diharapkan 404, tetapi mendapat {response.status_code}. "
    )

def test_get_favorite_id_tanpa_header_auth():
    """Negative: GET /favorites/:id tanpa header Authorization mengembalikan 401."""
    response = requests.get(f"{BASE_URL}/favorites/1", headers={})
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )

def test_get_favorite_id_token_tidak_valid():
    """Negative: GET /favorites/:id dengan token tidak valid mengembalikan 401."""
    response = requests.get(f"{BASE_URL}/favorites/1", headers={"Authorization": "Bearer token=token_palsu_tidak_valid"})
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )

def test_get_favorite_id_format_header_salah():
    """Negative: GET /favorites/:id dengan format header salah mengembalikan 401."""
    response = requests.get(f"{BASE_URL}/favorites/1", headers={"Authorization": "Bearer token_tanpa_prefix"})
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )

def test_get_favorite_id_header_kosong():
    """Negative: GET /favorites/:id dengan header Authorization kosong mengembalikan 401."""
    response = requests.get(f"{BASE_URL}/favorites/1", headers={"Authorization": ""})
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )
