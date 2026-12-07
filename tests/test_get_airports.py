import requests
from config.config import BASE_URL

def test_get_airports_berhasil():
    # Positive test case, GET /airports mengembalikan list bandara beserta links pagination.
    response = requests.get(f"{BASE_URL}/airports")
    assert response.status_code == 200
    print(response.status_code)
    print(response.text)

    body = response.json()
    bandara_pertama = body["data"][0]
    for field in ("name", "city", "country", "iata", "icao", "latitude", "longitude", "altitude", "timezone"):
        assert field in bandara_pertama["attributes"]

def test_get_airports_halaman_melebihi_batas():
    # Negative test case, GET /airports?page=99999 mengembalikan list data kosong.
    response = requests.get(f"{BASE_URL}/airports", params={"page": 99999})
    assert response.status_code == 200
    assert response.json()["data"] == []

def test_get_airports_page_nol():
    # Negative: Parameter page=0 tidak menyebabkan server error.
    response = requests.get(f"{BASE_URL}/airports", params={"page": "0"})
    assert response.status_code < 500
    if response.status_code == 200:
        assert "data" in response.json()

def test_get_airports_page_negatif():
    # Negative: Parameter page=-1 tidak menyebabkan server error (5xx).
    response = requests.get(f"{BASE_URL}/airports", params={"page": "-1"})
    assert response.status_code < 500
    if response.status_code == 200:
        assert "data" in response.json()

def test_get_airports_page_bukan_angka():
    # Negative: Parameter page=abc tidak menyebabkan server error (5xx).
    response = requests.get(f"{BASE_URL}/airports", params={"page": "abc"})
    assert response.status_code < 500
    if response.status_code == 200:
        assert "data" in response.json()
