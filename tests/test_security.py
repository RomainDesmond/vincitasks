# tests/test_security.py
import importlib
from pathlib import Path

import pytest

from app import create_app          # ADAPTER : votre factory
from app.db import get_db           # ADAPTER : où se trouve get_db


@pytest.fixture
def app(tmp_path):
    app = create_app({               # ADAPTER : config de test
        "TESTING": True,
        "DATABASE": str(tmp_path / "test.db"),
    })
    with app.app_context():
        db = get_db()
        db.execute("INSERT INTO tasks (title) VALUES (?)", ("Acheter du pain",))
        db.execute("INSERT INTO tasks (title) VALUES (?)", ("Appeler Paul",))
        db.commit()
    return app


@pytest.fixture
def client(app):
    return app.test_client()


# --- 1. Injection SQL (recherche) ---
def test_recherche_injection_sql_ne_renvoie_rien(client):
    resp = client.get("/tasks/search", query_string={"q": "' OR '1'='1"})  # ADAPTER
    body = resp.get_data(as_text=True)
    assert "Acheter du pain" not in body
    assert "Appeler Paul" not in body


# --- 2. YAML non sûr (import) ---
def test_import_yaml_refuse_objet_python(client, tmp_path):
    marqueur = tmp_path / "pwned"
    payload = f'!!python/object/apply:os.system ["touch {marqueur}"]'
    resp = client.post("/tasks/import", data=payload)  # ADAPTER
    assert resp.status_code == 400
    assert not marqueur.exists()


# --- 3. Serveur de développement ---
WSGI = Path(__file__).resolve().parent.parent / "wsgi.py"


def test_wsgi_sans_debug_ni_bind_toutes_interfaces():
    source = WSGI.read_text()
    assert "debug=True" not in source
    assert '"0.0.0.0"' not in source


def test_wsgi_valeurs_par_defaut_sures(monkeypatch):
    monkeypatch.delenv("FLASK_HOST", raising=False)
    monkeypatch.delenv("FLASK_DEBUG", raising=False)
    import wsgi
    importlib.reload(wsgi)
    assert wsgi.HOST == "127.0.0.1"
    assert wsgi.DEBUG is False