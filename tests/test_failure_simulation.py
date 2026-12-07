import pytest
import requests
from config.config import BASE_URL


def test_simulate_server_error_500():
    """Negative (X-Simulate): server-error mengembalikan 500 Internal Server Error."""
    response = requests.get(f"{BASE_URL}/airports", headers={"X-Simulate": "server-error"})
    assert response.status_code == 500, (
        f"Status diharapkan 500, tetapi mendapat {response.status_code}. "
    )


def test_simulate_service_unavailable_503():
    """Negative (X-Simulate): service-unavailable mengembalikan 503 dan header Retry-After: 30."""
    response = requests.get(f"{BASE_URL}/airports", headers={"X-Simulate": "service-unavailable"})
    assert response.status_code == 503, (
        f"Status diharapkan 503, tetapi mendapat {response.status_code}. "
    )
    assert response.headers.get("Retry-After") == "30"


def test_simulate_slow_response():
    """Negative (X-Simulate): slow:1 menunda response minimal 1 detik lalu tetap 200 OK."""
    response = requests.get(f"{BASE_URL}/airports", headers={"X-Simulate": "slow:1"})
    assert response.status_code == 200
    assert response.elapsed.total_seconds() >= 1.0


def test_simulate_malformed_json():
    """Negative (X-Simulate): malformed-json mengirim Content-Type JSON tetapi body gagal diparse."""
    response = requests.get(f"{BASE_URL}/airports", headers={"X-Simulate": "malformed-json"})
    assert "application/json" in response.headers.get("Content-Type", "")
    with pytest.raises(requests.exceptions.JSONDecodeError):
        response.json()


def test_simulate_wrong_content_type():
    """Negative (X-Simulate): wrong-content-type mengirim body JSON valid dengan Content-Type text/html."""
    response = requests.get(f"{BASE_URL}/airports", headers={"X-Simulate": "wrong-content-type"})
    assert response.status_code == 200
    assert "text/html" in response.headers.get("Content-Type", "")
    assert "data" in response.json()


def test_simulate_nilai_header_tidak_dikenal():
    """Negative (X-Simulate): Nilai header yang tidak dikenali mengembalikan 400 Bad Request."""
    response = requests.get(f"{BASE_URL}/airports", headers={"X-Simulate": "skenario-tidak-ada"})
    assert response.status_code == 400, (
        f"Status diharapkan 400, tetapi mendapat {response.status_code}. "
    )
