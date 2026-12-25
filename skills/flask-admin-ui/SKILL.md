---
name: flask-admin-ui
description: Add, customize, or review Flask admin interfaces with flask-admin-ui (drop-in flask_admin replacement with a self-hosted light/dark UI). Use when building Flask CRUD admin views, securing admin endpoints, configuring CSP nonces, or theming CSS variables.
---

# Flask Admin with flask-admin-ui

1. Inspect the target Flask app's dependency file, app factory, database layer
   (SQLAlchemy, Peewee, PyMongo, MongoEngine, or FileAdmin), and authentication
   middleware.
2. Install `flask-admin-ui` with only the required extra (e.g.
   `flask-admin-ui[sqlalchemy]`). The import path is `flask_admin` — if
   upstream `Flask-Admin` is already installed, replace it rather than
   installing both.
3. Instantiate `Admin(app, name=...)` (defaults to `AdminTheme()`). Register
   views once at startup (`admin.init_app(app)` for app factories).
4. Always secure admin views in production: override `is_accessible()` and
   `inaccessible_callback()` on both `AdminIndexView` and `ModelView`
   subclasses. Never expose unauthenticated admin routes.
5. Pass `csp_nonce_generator` to `Admin(...)` when serving a strict Content
   Security Policy. Core pages load only 3 self-hosted static files
   (`admin.bundle.min.css`, `theme.js`, `admin.bundle.min.js`) with no
   external CDN calls.
6. To customize the palette without rebuilding bundles, pass `extra_css`
   overriding `--background`, `--surface`, `--text`, `--muted`, and `--line`.
7. Verify with Flask's `test_client()` that unauthenticated requests are
   blocked, authenticated list/create/edit/delete flows succeed, and CSP nonces
   are present on all `<script>` tags.
