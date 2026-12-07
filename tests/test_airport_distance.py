import requests
from config.config import BASE_URL
from data.data import DISTANCE_DATA

def test_airport_distance():
    # Positive test case, POST /airports/distance menghitung jarak antara HLP dan NRT.
    payload = DISTANCE_DATA["valid"]
    response = requests.post(f"{BASE_URL}/airports/distance", json=payload)
    assert response.status_code == 200
    print(response.status_code)
    print(response.text)

    data = response.json()["data"]
    assert data["id"] == f"{payload['from']}-{payload['to']}"
    assert data["type"] == "airport_distance"

    attrs = data["attributes"]
    assert attrs["from_airport"]["iata"] == payload["from"]
    assert attrs["to_airport"]["iata"] == payload["to"]
    assert attrs["kilometers"] > 0
    assert attrs["miles"] > 0
    assert attrs["nautical_miles"] > 0

def test_airport_distance_bandara_sama():
    # Jarak from dan to bandara yang sama (KIX-KIX) bernilai 0.0.
    payload = DISTANCE_DATA["same_airport"]
    response = requests.post(f"{BASE_URL}/airports/distance", json=payload)
    assert response.status_code == 200

    attrs = response.json()["data"]["attributes"]
    assert attrs["kilometers"] == 0.0
    assert attrs["miles"] == 0.0
    assert attrs["nautical_miles"] == 0.0

def test_airport_distance_from_tidak_valid():
    # Negative test case, Parameter 'from' tidak valid
    response = requests.post(f"{BASE_URL}/airports/distance", json=DISTANCE_DATA["invalid_from"])
    assert response.status_code == 422, (
        f"Status bukan 422, tetapi mendapat {response.status_code}. "
    )

def test_airport_distance_to_tidak_valid():
    # Negative test case, Parameter 'to' tidak valid
    response = requests.post(f"{BASE_URL}/airports/distance", json=DISTANCE_DATA["invalid_to"])
    assert response.status_code == 422, (
        f"Status bukan 422, tetapi mendapat {response.status_code}. "
    )

def test_airport_distance_tanpa_from():
    # Negative test case, Request tanpa parameter 'from'
    response = requests.post(f"{BASE_URL}/airports/distance", json=DISTANCE_DATA["missing_from"])
    assert response.status_code == 422, (
        f"Status bukan 422, tetapi mendapat {response.status_code}. "
    )

def test_airport_distance_tanpa_to():
    # Negative test case, Request tanpa parameter 'to'
    response = requests.post(f"{BASE_URL}/airports/distance", json=DISTANCE_DATA["missing_to"])
    assert response.status_code == 422, (
        f"Status bukan 422, tetapi mendapat {response.status_code}. "
    )

def test_airport_distance_nilai_kosong():
    # Negative test case, Parameter 'from' dan 'to' bernilai kosong
    response = requests.post(f"{BASE_URL}/airports/distance", json=DISTANCE_DATA["empty_values"])
    assert response.status_code == 422, (
        f"Status bukan 422, tetapi mendapat {response.status_code}. "
    )

def test_airport_distance_body_kosong():
    # Negative test case, Request dengan body kosong
    response = requests.post(f"{BASE_URL}/airports/distance", json={})
    assert response.status_code == 422, (
        f"Status bukan 422, tetapi mendapat {response.status_code}. "
    )
