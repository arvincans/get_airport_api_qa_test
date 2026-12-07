import os
from config.config import BASE_URL  # memastikan .env sudah dimuat

VALID_EMAIL = "arvincansius@gmail.com"
VALID_PASSWORD = "a1b2c3d4e5"
LOGIN_DATA = {
    "valid_user": {
        "email": VALID_EMAIL,
        "password": VALID_PASSWORD,
    },
    "invalid_email": {
        "email": "tidak_terdaftar_12345@gmail.com",
        "password": VALID_PASSWORD,
    },
    "invalid_password": {
        "email": VALID_EMAIL,
        "password": "password_yang_salah_123!",
    },
    "invalid_email_format": {
        "email": "bukan-format-email",
        "password": "password123",
    },
    "empty_credentials": {
        "email": "",
        "password": "",
    },
}

EXPECTED_AIRPORT = {
    "id": "KIX",
    "type": "airport",
    "attributes": {
        "name": "Kansai International Airport",
        "country": "Japan",
        "city": "Osaka",
        "iata": "KIX",
        "icao": "RJBB",
        "latitude": "34.427299",
        "longitude": "135.244003",
        "altitude": 26,
        "timezone": "Asia/Tokyo",
    },
}

DISTANCE_DATA = {
    "valid": {
        "from": "HLP",
        "to": "NRT"
    },
    "same_airport": {
        "from": "KIX",
        "to": "KIX"
    },
    "invalid_from": {
        "from": "XXX",
        "to": "NRT"
    },
    "invalid_to": {
        "from": "HLP",
        "to": "XXX"
    },
    "missing_from": {
        "to": "NRT"
    },
    "missing_to": {
        "from": "HLP"
    },
    "empty_values": {
        "from": "",
        "to": ""
    },
}

FAVORITE_DATA = {
    "create_valid": {
        "airport_id": "NRT",
        "note": "Bandara transit favorit di Jepang",
    },
    "create_without_note": {
        "airport_id": "HND",
    },
    "fixture_default": {
        "airport_id": "KIX",
        "note": "Test Catatan awal",
    },
    "update_note": {
        "note": "Update catatan",
    },
    "invalid_airport": {
        "airport_id": "XXX",
        "note": "Bandara tidak valid",
    },
}

INVALID_AUTH_CASES = [
    ("tanpa_header_auth", {}),
    ("token_tidak_valid", {"Authorization": "Bearer token=token_palsu_tidak_valid"}),
    ("format_header_salah", {"Authorization": "Bearer token_tanpa_prefix"}),
    ("header_kosong", {"Authorization": ""}),
]

FAVORITE_DATA = {
    "create_valid": {
        "airport_id": "NRT",
        "note": "Bandara transit favorit di Jepang",
    },
    "create_without_note": {
        "airport_id": "HND",
    },
    "fixture_default": {
        "airport_id": "KIX",
        "note": "Catatan awal untuk pengujian",
    },
    "update_note": {
        "note": "Catatan sudah diperbarui melalui PATCH",
    },
    "invalid_airport": {
        "airport_id": "XXX",
        "note": "Bandara tidak valid",
    },
}

INVALID_AUTH_CASES = [
    ("tanpa_header_auth", {}),
    ("token_tidak_valid", {"Authorization": "Bearer token=token_palsu_tidak_valid"}),
    ("format_header_salah", {"Authorization": "Bearer token_tanpa_prefix"}),
    ("header_kosong", {"Authorization": ""}),
]