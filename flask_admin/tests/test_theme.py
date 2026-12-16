import pytest
from flask import Flask

from flask_admin import Admin
from flask_admin.menu import MenuLink
from flask_admin.theme import Bootstrap4Theme
from flask_admin.theme import BootstrapTheme
from flask_admin.theme import GraphiteTheme

FONT_AWESOME_CSS = "font-awesome.min.css"


def get_index_html(app: Flask) -> str:
    rv = app.test_client().get("/admin/")
    assert rv.status_code == 200
    return rv.data.decode("utf-8")


def test_bootstrap4_uses_local_styles_without_font_awesome(app: Flask, babel: object | None) -> None:
    Admin(app, theme=Bootstrap4Theme())

    html = get_index_html(app)
    assert "admin/css/bootstrap4/admin.css" in html
    assert FONT_AWESOME_CSS not in html


def test_graphite_skips_font_awesome(app: Flask, babel: object | None) -> None:
    Admin(app, theme=GraphiteTheme())

    html = get_index_html(app)
    assert "admin/css/graphite.css" in html
    assert FONT_AWESOME_CSS not in html


@pytest.mark.parametrize("theme", [Bootstrap4Theme(), GraphiteTheme()])
def test_legacy_fa_menu_icon_uses_local_styles(
    app: Flask, babel: object | None, theme: BootstrapTheme
) -> None:
    admin = Admin(app, theme=theme)
    admin.add_link(
        MenuLink(
            "Docs", url="/docs", category="Help", icon_type="fa", icon_value="fa-book"
        )
    )

    html = get_index_html(app)
    assert "admin/css/bootstrap4/admin.css" in html
    assert '<i class="admin-menu-icon fa-book" aria-hidden="true"></i>' in html
    assert FONT_AWESOME_CSS not in html
