import pytest


@pytest.mark.parametrize(
    "path, expected_text",
    [
        ("/", b"Move materials with clarity"),
        ("/about", b"Trusted supply is built"),
        ("/products", b"Porcelain tile"),
        ("/contact", b"Bring the next requirement"),
    ],
)
def test_public_pages_render(client, path, expected_text):
    response = client.get(path)

    assert response.status_code == 200
    assert expected_text in response.data


def test_unknown_page_returns_branded_404(client):
    response = client.get("/not-a-page")

    assert response.status_code == 404
    assert b"This page is not on the route" in response.data


def test_contact_form_validates_without_storing_or_sending(client):
    response = client.post(
        "/contact",
        data={
            "name": "A Test Person",
            "email": "person@example.com",
            "company": "Example Company",
            "message": "Please share the available material categories and lead times.",
            "submit": "Prepare enquiry",
        },
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"no delivery provider is configured" in response.data


def test_contact_form_rejects_short_message(client):
    response = client.post(
        "/contact",
        data={"name": "A Test Person", "email": "person@example.com", "message": "short"},
    )

    assert response.status_code == 400
    assert b"Field must be between 20 and 2000 characters long" in response.data
