<h1 align="center">flask-admin-ui</h1>

<p align="center"><strong>Self-hosted, modern light/dark admin interface framework for Flask.</strong></p>

<p align="center">
  <img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-3776AB">
  <img alt="Self-hosted assets" src="https://img.shields.io/badge/assets-self--hosted-00796B">
  <img alt="Light/Dark UI" src="https://img.shields.io/badge/theme-light%2Fdark-1F2937">
  <a href="https://github.com/wangsha/flask-admin-ui/blob/main/LICENSE.txt"><img alt="License BSD-3-Clause" src="https://img.shields.io/badge/license-BSD--3--Clause-brightgreen.svg"></a>
</p>

<p align="center">
  <a href="#features">Features</a> ·
  <a href="#security">Security</a> ·
  <a href="#why-a-separate-release">Why a separate release</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#coding-agents">Coding agents</a> ·
  <a href="#credits">Credits</a>
</p>

A drop-in `flask_admin` replacement for Flask applications with a dense,
light/dark UI and **3 self-hosted static assets** (`admin.bundle.min.css`,
`theme.js`, `admin.bundle.min.js`) — zero external CDN calls on core pages.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/admin-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/admin-light.png">
  <img src="docs/images/admin-dark.png" alt="flask-admin-ui dashboard showing the dark interface with navigation, view search, and model table." width="100%">
</picture>

## Features

- **Drop-in `flask_admin` import** — swap `Flask-Admin` for `flask-admin-ui` in your dependencies without changing your Python imports.
- **Modern light/dark UI** — high-contrast, dense administrative interface with instant light/dark switching before first paint (`theme.js`) and built-in navbar view search.
- **3 bundled static requests** — merges Bootstrap 4, admin styles, and theme styles into `admin.bundle.min.css` and all 8 tail scripts into `admin.bundle.min.js` (down from 12 requests).
- **All backends included** — SQLAlchemy (Flask-SQLAlchemy & Flask-SQLAlchemy-Lite), Peewee, PyMongo, MongoEngine, GeoAlchemy, FileAdmin (local, S3, Azure), and Redis CLI all render through the new UI automatically via optional extras.
- **Coding agent skill** — installable skill guiding Flask admin setup, authentication, CSP nonces, and tests → [Coding agents](#coding-agents).

## Security

Admin panels have high-privilege access to application data. `flask-admin-ui` reduces frontend and supply-chain exposure by default:

- **Self-hosted JS & CSS (supply-chain protection):** Core pages serve all JavaScript and CSS directly from your application's static endpoint — **no third-party CDNs, no external web fonts, and no remote Bootswatch themes**. Even if an upstream CDN is compromised, hijacked, or unreachable, your admin panel cannot execute third-party scripts from it, and it works out of the box in air-gapped or private networks.
- **Strict Content Security Policy (CSP) support:** Pass `csp_nonce_generator` to `Admin(...)` to inject per-request nonces into every `<script>` and `<link>` tag.
- **Minimal static surface:** Only 3 static files are loaded on standard pages (`admin.bundle.min.css`, `theme.js`, `admin.bundle.min.js`), with source map references stripped and Font Awesome replaced by inline/local SVG icons.

## Why a separate release?

This project started as a fork of [pallets-eco/flask-admin](https://github.com/pallets-eco/flask-admin) and diverged too far in design and scope for an upstream pull request:

1. **Opinionated single theme:** Upstream `Flask-Admin` maintains backward compatibility for Bootstrap 4, Bootswatch swatches, and legacy CDN assets. `flask-admin-ui` removes `Bootstrap4Theme` and swatch/CDN logic to ship one cohesive light/dark theme.
2. **Bundled, self-hosted assets:** Consolidating 12 static requests into 3 self-hosted bundles changes the static layout and removes individual vendored files from the wheel.
3. **Independent release cadence:** Shipping as `flask-admin-ui` lets this UI and security model evolve without breaking upstream `Flask-Admin` users.

## Quick start

### 1. Install

```sh
python -m pip install "flask-admin-ui[sqlalchemy]"
```

Other optional extras: `[sqlalchemy-lite]`, `[peewee]`, `[pymongo]`, `[mongoengine]`, `[geoalchemy]`, `[s3]`, `[azure-blob-storage]`, `[rediscli]`, `[export]`, `[images]`, `[translation]`, `[all]`.

### 2. Add to your Flask app

```python
from flask import Flask
from flask_admin import Admin
from flask_admin.contrib.sqla import ModelView

app = Flask(__name__)
app.secret_key = "change-me"

admin = Admin(app, name="My Workspace")  # Uses AdminTheme() by default
# admin.add_view(ModelView(User, db.session))
```

Override `--background`, `--surface`, `--text`, `--muted`, and `--line` in a view's `extra_css` to customize the palette.

### 3. Rebuilding static bundles (contributors)

Editable CSS and JS sources live in `assets/css/` and `assets/js/` (excluded from the wheel). After editing any source file, regenerate the bundles:

```sh
python scripts/build_bundles.py
```

## Coding agents

Install the `flask-admin-ui` skill in a Flask repository to guide your coding agent through admin setup, access control, CSP nonces, and tests:

```sh
npx skills add wangsha/flask-admin-ui --skill flask-admin-ui
```

## Credits

`flask-admin-ui` is an independent continuation of [Flask-Admin](https://github.com/pallets-eco/flask-admin), originally created by **Serge S. Koval** and maintained by the **Pallets Community Ecosystem** and its contributors. Thank you to everyone who built and maintained Flask-Admin.

Maintained by [Sha (@wangsha)](https://github.com/wangsha).

## License

Released under the [BSD-3-Clause license](LICENSE.txt), preserving the original Pallets Community Ecosystem copyright.
