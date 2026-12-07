import requests
from config.config import BASE_URL


def test_delete_favorite_berhasil(auth_headers, created_favorite):
    """Positive: DELETE /favorites/:id menghapus favorit (204) dan tidak bisa diambil lagi (404)."""
    favorite_id = created_favorite["id"]
    response = requests.delete(f"{BASE_URL}/favorites/{favorite_id}", headers=auth_headers)
    assert response.status_code == 204
    assert response.text == ""

    # Verifikasi data sudah benar-benar terhapus
    verify_resp = requests.get(f"{BASE_URL}/favorites/{favorite_id}", headers=auth_headers)
    assert verify_resp.status_code == 404, (
        f"Status diharapkan 404, tetapi mendapat {verify_resp.status_code}. "
    )


def test_delete_favorite_dua_kali(auth_headers, created_favorite):
    """Negative: Menghapus ID favorit yang sama dua kali -> ke-1 (204), ke-2 (404)."""
    favorite_id = created_favorite["id"]

    first_resp = requests.delete(f"{BASE_URL}/favorites/{favorite_id}", headers=auth_headers)
    assert first_resp.status_code == 204

    response = requests.delete(f"{BASE_URL}/favorites/{favorite_id}", headers=auth_headers)
    assert response.status_code == 404, (
        f"Status diharapkan 404, tetapi mendapat {response.status_code}. "
    )


def test_delete_favorite_id_tidak_terdaftar(auth_headers):
    """Negative: DELETE /favorites/:id dengan ID tidak ada mengembalikan 404."""
    response = requests.delete(f"{BASE_URL}/favorites/99999999", headers=auth_headers)
    assert response.status_code == 404, (
        f"Status diharapkan 404, tetapi mendapat {response.status_code}. "
    )


def test_delete_favorite_id_bukan_angka(auth_headers):
    """Negative: DELETE /favorites/:id dengan ID bukan angka mengembalikan 404."""
    response = requests.delete(f"{BASE_URL}/favorites/abc", headers=auth_headers)
    assert response.status_code == 404, (
        f"Status diharapkan 404, tetapi mendapat {response.status_code}. "
    )


def test_delete_favorite_tanpa_header_auth():
    """Negative: DELETE /favorites/:id tanpa header Authorization mengembalikan 401."""
    response = requests.delete(f"{BASE_URL}/favorites/1", headers={})
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )


def test_delete_favorite_token_tidak_valid():
    """Negative: DELETE /favorites/:id dengan token tidak valid mengembalikan 401."""
    response = requests.delete(f"{BASE_URL}/favorites/1", headers={"Authorization": "Bearer token=token_palsu_tidak_valid"})
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )


def test_delete_favorite_format_header_salah():
    """Negative: DELETE /favorites/:id dengan format header salah mengembalikan 401."""
    response = requests.delete(f"{BASE_URL}/favorites/1", headers={"Authorization": "Bearer token_tanpa_prefix"})
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )


def test_delete_favorite_header_kosong():
    """Negative: DELETE /favorites/:id dengan header Authorization kosong mengembalikan 401."""
    response = requests.delete(f"{BASE_URL}/favorites/1", headers={"Authorization": ""})
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )
