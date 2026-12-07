import requests
from config.config import BASE_URL
from fixtures.auth import assert_pagination_links


def test_get_favorites_berhasil(auth_headers, created_favorite):
    """Positive: GET /favorites mengembalikan daftar favorit beserta links pagination."""
    response = requests.get(f"{BASE_URL}/favorites", headers=auth_headers)
    assert response.status_code == 200

    body = response.json()
    assert_pagination_links(body)

    ids = [item["id"] for item in body["data"]]
    assert created_favorite["id"] in ids


def test_get_favorites_halaman_melebihi_batas(auth_headers):
    """Edge case: GET /favorites?page=999 mengembalikan list kosong."""
    response = requests.get(f"{BASE_URL}/favorites", headers=auth_headers, params={"page": 999})
    assert response.status_code == 200
    assert response.json()["data"] == []


def test_get_favorites_tanpa_header_auth():
    """Negative: GET /favorites tanpa header Authorization mengembalikan 401."""
    response = requests.get(f"{BASE_URL}/favorites", headers={})
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )


def test_get_favorites_token_tidak_valid():
    """Negative: GET /favorites dengan token tidak valid mengembalikan 401."""
    response = requests.get(f"{BASE_URL}/favorites", headers={"Authorization": "Bearer token=token_palsu_tidak_valid"})
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )


def test_get_favorites_format_header_salah():
    """Negative: GET /favorites dengan format header salah mengembalikan 401."""
    response = requests.get(f"{BASE_URL}/favorites", headers={"Authorization": "Bearer token_tanpa_prefix"})
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )


def test_get_favorites_header_kosong():
    """Negative: GET /favorites dengan header Authorization kosong mengembalikan 401."""
    response = requests.get(f"{BASE_URL}/favorites", headers={"Authorization": ""})
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )
