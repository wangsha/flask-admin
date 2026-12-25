# Working on flask-admin-ui

The distribution is `flask-admin-ui`. The import is `flask_admin` (drop-in
replacement for upstream `Flask-Admin`).
For adding an admin interface to a consumer Flask service, follow
[the installable skill](skills/flask-admin-ui/SKILL.md).

## Local verification

From the repository root run:

```sh
python scripts/build_bundles.py
.venv/bin/pytest flask_admin/tests/test_theme.py flask_admin/tests/test_csp.py flask_admin/tests/test_base.py
```

## Asset workflow

- Editable CSS/JS sources live under `assets/css/` and `assets/js/` (excluded
  from the wheel).
- Never edit `flask_admin/static/admin/css/admin.bundle.min.css` or
  `flask_admin/static/admin/js/admin.bundle.min.js` directly. Edit the source
  files under `assets/` and run `python scripts/build_bundles.py`.

## Boundaries to preserve

- **Self-hosted by default:** Core admin pages must load only local static
  assets (`admin.bundle.min.css`, `theme.js`, `admin.bundle.min.js`)
  with zero external CDN requests.
- **Single built-in theme:** Do not reintroduce Bootswatch swatches or legacy
  Bootstrap themes.
- **CSP compatibility:** Every `<script>` and `<link>` in base templates must
  include `{{ admin_csp_nonce_attribute }}` and avoid un-nonced inline scripts.
- **Backend compatibility:** Keep all `contrib` backends (`sqla`, `peewee`,
  `pymongo`, `mongoengine`, `geoa`, `fileadmin`, `rediscli`) working through the
  shared templates and optional extras.
