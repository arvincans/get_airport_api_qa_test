import requests
from config.config import BASE_URL

def test_clear_all_favorite_berhasil(auth_headers, created_favorite):
    # Positive test case, DELETE /favorites/clear_all menghapus seluruh favorit dan mengembalikan 204."""
    response = requests.delete(f"{BASE_URL}/favorites/clear_all", headers=auth_headers)
    assert response.status_code == 204
    assert response.text == ""

    # Verifikasi daftar favorit benar-benar kosong setelah clear_all
    verify_resp = requests.get(f"{BASE_URL}/favorites", headers=auth_headers)
    assert verify_resp.status_code == 200
    assert verify_resp.json()["data"] == []

def test_clear_all_favorite_saat_sudah_kosong(auth_headers):
    # Memanggil DELETE /favorites/clear_all ketika daftar sudah kosong tetap 204."""
    requests.delete(f"{BASE_URL}/favorites/clear_all", headers=auth_headers)

    response = requests.delete(f"{BASE_URL}/favorites/clear_all", headers=auth_headers)
    assert response.status_code == 204
    assert response.text == ""

def test_clear_all_favorite_tanpa_header_auth():
    # Negative test case, DELETE /favorites/clear_all tanpa header Authorization
    response = requests.delete(f"{BASE_URL}/favorites/clear_all", headers={})
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )

def test_clear_all_favorite_token_tidak_valid():
    # Negative test case, DELETE /favorites/clear_all dengan token tidak valid
    response = requests.delete(
        f"{BASE_URL}/favorites/clear_all",
        headers={"Authorization": "Bearer token=token_palsu_tidak_valid"},
    )
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )

def test_clear_all_favorite_format_header_salah():
    # Negative test case, DELETE /favorites/clear_all dengan format header salah
    response = requests.delete(
        f"{BASE_URL}/favorites/clear_all",
        headers={"Authorization": "Bearer token_tanpa_prefix"},
    )
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )

def test_clear_all_favorite_header_kosong():
    # Negative test case, DELETE /favorites/clear_all dengan header Authorization kosong
    response = requests.delete(f"{BASE_URL}/favorites/clear_all", headers={"Authorization": ""})
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )
