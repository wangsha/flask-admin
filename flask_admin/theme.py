import typing
from dataclasses import dataclass


@dataclass
class Theme:
    folder: str  # The templates folder name to use
    base_template: str


@dataclass
class AdminTheme(Theme):
    """Dark/light, high-contrast theme for dense administrative interfaces.

    Uses bundled, self-hosted Bootstrap 4 components and JavaScript; no build
    step is needed.

    Usage::

        admin = Admin(app, name="My workspace", theme=AdminTheme())

    Override the ``--background``, ``--surface``, ``--text``, ``--muted``, and
    ``--line`` CSS variables in a view's ``extra_css`` to customize the palette.
    """

    folder: typing.Literal["bootstrap4"] = "bootstrap4"
    base_template: str = "admin/base.html"
    fluid: bool = True
    stylesheets: tuple[str, ...] = ("admin/css/admin.bundle.min.css",)
