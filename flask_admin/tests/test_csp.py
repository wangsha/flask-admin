import secrets
import typing as t

import pytest
from bs4 import BeautifulSoup
from flask import Flask

from flask_admin import Admin


@pytest.fixture
def nonce() -> str:
    return secrets.token_urlsafe(32)


@pytest.fixture
def admin(
    app: Flask, babel: object | None, nonce: str
) -> t.Generator[Admin, None, None]:
    def csp_nonce_generator() -> str:
        return nonce

    admin = Admin(app, csp_nonce_generator=csp_nonce_generator)
    yield admin


def test_csp_nonces_injected(app: Flask, admin: Admin, nonce: str) -> None:
    client = app.test_client()
    rv = client.get("/admin/")
    assert rv.status_code == 200

    soup = BeautifulSoup(rv.data, "html.parser")

    scripts = soup.select("script")
    assert len(scripts) == 2
    for tag in scripts:
        assert tag.attrs["nonce"] == nonce

    styles = soup.select("style")
    assert len(styles) == 0
    for tag in styles:
        assert tag.attrs["nonce"] == nonce


def test_security_headers_default(app: Flask, babel: object | None) -> None:
    Admin(app)
    rv = app.test_client().get("/admin/")
    assert rv.status_code == 200
    assert rv.headers["X-Frame-Options"] == "DENY"
    assert rv.headers["X-Content-Type-Options"] == "nosniff"
    assert rv.headers["Referrer-Policy"] == "no-referrer"
    assert rv.headers["Cache-Control"] == "no-store"
    assert "Content-Security-Policy" not in rv.headers


def test_security_headers_disabled(app: Flask, babel: object | None) -> None:
    Admin(app, security_headers=False)
    rv = app.test_client().get("/admin/")
    assert rv.status_code == 200
    assert "X-Frame-Options" not in rv.headers
    assert "X-Content-Type-Options" not in rv.headers


def test_auto_csp_header_and_nonce(app: Flask, babel: object | None) -> None:
    Admin(app, csp=True)
    rv = app.test_client().get("/admin/")
    assert rv.status_code == 200
    csp = rv.headers["Content-Security-Policy"]
    assert "script-src 'self' 'nonce-" in csp
    assert "frame-ancestors 'none'" in csp

    soup = BeautifulSoup(rv.data, "html.parser")
    scripts = soup.select("script")
    assert len(scripts) == 2
    nonces = {tag.attrs["nonce"] for tag in scripts}
    assert len(nonces) == 1
    nonce = next(iter(nonces))
    assert f"'nonce-{nonce}'" in csp
