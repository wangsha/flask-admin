import typing as t

import pytest
from flask import Flask

from flask_admin import Admin
from flask_admin.menu import MenuLink
from flask_admin.theme import AdminTheme

FONT_AWESOME_CSS = "font-awesome.min.css"


def get_index_html(app: Flask) -> str:
    rv = app.test_client().get("/admin/")
    assert rv.status_code == 200
    return rv.data.decode("utf-8")


def test_theme_uses_bundled_assets_without_font_awesome(
    app: Flask, babel: object | None
) -> None:
    Admin(app, theme=AdminTheme())

    html = get_index_html(app)
    assert "admin/css/admin.bundle.min.css" in html
    assert "admin/js/theme.js" in html
    assert "admin/js/admin.bundle.min.js" in html
    assert FONT_AWESOME_CSS not in html


def test_legacy_fa_menu_icon_uses_local_styles(
    app: Flask, babel: object | None
) -> None:
    admin = Admin(app, theme=AdminTheme())
    admin.add_link(
        MenuLink(
            "Docs", url="/docs", category="Help", icon_type="fa", icon_value="fa-book"
        )
    )

    html = get_index_html(app)
    assert "admin/css/admin.bundle.min.css" in html
    assert '<i class="admin-menu-icon fa-book" aria-hidden="true"></i>' in html
    assert FONT_AWESOME_CSS not in html


@pytest.mark.parametrize("page", [0, 1, 2])
def test_pager_arrows(app: Flask, page: int) -> None:
    Admin(app, theme=AdminTheme())
    with app.test_request_context("/admin/"):
        lib: t.Any = app.jinja_env.get_template("admin/lib.html").make_module(
            {"_gettext": str}
        )
        simple = lib.simple_pager(page, page < 2, str)
        numbered = lib.pager(page, 3, str)

    for html in (simple, numbered):
        assert 'aria-label="Previous page">&lsaquo;</a>' in html
        assert 'aria-label="Next page">&rsaquo;</a>' in html
    assert "&laquo;" not in simple and "&raquo;" not in simple
    assert 'aria-label="First page">&laquo;</a>' in numbered
    assert 'aria-label="Last page">&raquo;</a>' in numbered
