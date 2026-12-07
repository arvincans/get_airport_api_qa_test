def assert_jsonapi_error(response, expected_status):
    """
    Memvalidasi status code dan struktur error JSON:API sesuai dokumentasi Airport Gap:
    {"errors": [{"status": "...", "title": "...", "detail": "..."}]}
    """
    assert response.status_code == expected_status, (
        f"Status diharapkan {expected_status}, tetapi mendapat {response.status_code}. "
        f"Body: {response.text}"
    )
    body = response.json()
    assert "errors" in body, f"Key 'errors' tidak ditemukan pada response: {body}"
    assert isinstance(body["errors"], list) and len(body["errors"]) > 0
    first_error = body["errors"][0]
    assert str(first_error.get("status")) == str(expected_status)
    assert "title" in first_error
    assert "detail" in first_error


def assert_pagination_links(body):
    """Memvalidasi objek links pagination JSON:API."""
    assert "links" in body, f"Key 'links' tidak ditemukan pada response: {body}"
    links = body["links"]
    for key in ("first", "last", "next", "prev", "self"):
        assert key in links, f"Key pagination '{key}' tidak ditemukan di links: {links}"
