import requests
from config.config import BASE_URL
from data.data import EXPECTED_AIRPORT

def test_get_airport_id_berhasil():
    # Positive test case, GET /airports/KIX mengembalikan detail bandara KIX sesuai ekspektasi.
    iata = EXPECTED_AIRPORT["id"]
    response = requests.get(f"{BASE_URL}/airports/{iata}")
    assert response.status_code == 200

    data = response.json()["data"]
    assert data["id"] == EXPECTED_AIRPORT["id"]
    assert data["type"] == EXPECTED_AIRPORT["type"]
    for key, expected_value in EXPECTED_AIRPORT["attributes"].items():
        assert data["attributes"][key] == expected_value

def test_get_airport_id_tidak_terdaftar():
    # Negative test case, Kode IATA tidak terdaftar (ZZZ)
    response = requests.get(f"{BASE_URL}/airports/ZZZ")
    assert response.status_code == 404, (
        f"Status bukan 404, tetapi mendapat {response.status_code}. "
    )

def test_get_airport_id_format_angka():
    # Negative test case, Kode IATA berupa angka (123)
    response = requests.get(f"{BASE_URL}/airports/123")
    assert response.status_code == 404, (
        f"Status bukan 404, tetapi mendapat {response.status_code}. "
    )

def test_get_airport_id_lebih_dari_tiga_karakter():
    # Negative test case, Kode IATA tidak ada (JAKARTA)
    response = requests.get(f"{BASE_URL}/airports/JAKARTA")
    assert response.status_code == 404, (
        f"Status bukan 404, tetapi mendapat {response.status_code}. "
    )

def test_get_airport_id_huruf_kecil():
    # Negative test case, Kode IATA huruf kecil (kix)
    response = requests.get(f"{BASE_URL}/airports/kix")
    assert response.status_code == 404, (
        f"Status bukan 404, tetapi mendapat {response.status_code}. "
    )
