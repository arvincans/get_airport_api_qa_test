import requests
from config.config import BASE_URL
from data.data import FAVORITE_DATA


def test_update_favorite_note_berhasil(auth_headers, created_favorite):
    """Positive: PATCH /favorites/:id berhasil memperbarui catatan favorit."""
    favorite_id = created_favorite["id"]
    payload = FAVORITE_DATA["update_note"]

    response = requests.patch(
        f"{BASE_URL}/favorites/{favorite_id}",
        headers=auth_headers,
        json=payload,
    )
    assert response.status_code == 200

    data = response.json()["data"]
    assert data["id"] == favorite_id
    assert data["type"] == "favorite"
    assert data["attributes"]["note"] == payload["note"]


def test_update_favorite_note_id_tidak_terdaftar(auth_headers):
    """Negative: PATCH /favorites/:id dengan ID tidak ada mengembalikan 404."""
    response = requests.patch(
        f"{BASE_URL}/favorites/99999999",
        headers=auth_headers,
        json=FAVORITE_DATA["update_note"],
    )
    assert response.status_code == 404, (
        f"Status diharapkan 404, tetapi mendapat {response.status_code}. "
    )


def test_update_favorite_note_id_bukan_angka(auth_headers):
    """Negative: PATCH /favorites/:id dengan ID bukan angka mengembalikan 404."""
    response = requests.patch(
        f"{BASE_URL}/favorites/abc",
        headers=auth_headers,
        json=FAVORITE_DATA["update_note"],
    )
    assert response.status_code == 404, (
        f"Status diharapkan 404, tetapi mendapat {response.status_code}. "
    )


def test_update_favorite_note_tanpa_header_auth():
    """Negative: PATCH /favorites/:id tanpa header Authorization mengembalikan 401."""
    response = requests.patch(
        f"{BASE_URL}/favorites/1",
        headers={},
        json=FAVORITE_DATA["update_note"],
    )
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )


def test_update_favorite_note_token_tidak_valid():
    """Negative: PATCH /favorites/:id dengan token tidak valid mengembalikan 401."""
    response = requests.patch(
        f"{BASE_URL}/favorites/1",
        headers={"Authorization": "Bearer token=token_palsu_tidak_valid"},
        json=FAVORITE_DATA["update_note"],
    )
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )


def test_update_favorite_note_format_header_salah():
    """Negative: PATCH /favorites/:id dengan format header salah mengembalikan 401."""
    response = requests.patch(
        f"{BASE_URL}/favorites/1",
        headers={"Authorization": "Bearer token_tanpa_prefix"},
        json=FAVORITE_DATA["update_note"],
    )
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )


def test_update_favorite_note_header_kosong():
    """Negative: PATCH /favorites/:id dengan header Authorization kosong mengembalikan 401."""
    response = requests.patch(
        f"{BASE_URL}/favorites/1",
        headers={"Authorization": ""},
        json=FAVORITE_DATA["update_note"],
    )
    assert response.status_code == 401, (
        f"Status diharapkan 401, tetapi mendapat {response.status_code}. "
    )
