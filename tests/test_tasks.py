import os
import re

import pytest
import yaml

# ============================================================
# TESTS FONCTIONNELS EXISTANTS
# ============================================================

def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"


def test_create_and_list(client):
    resp = client.post("/tasks", json={"title": "Écrire le pipeline"})
    assert resp.status_code == 201
    assert resp.get_json()["done"] is False
    tasks = client.get("/tasks").get_json()
    assert [t["title"] for t in tasks] == ["Écrire le pipeline"]


def test_title_required(client):
    resp = client.post("/tasks", json={"title": "  "})
    assert resp.status_code == 400


def test_complete_task(client):
    task_id = client.post(
        "/tasks", json={"title": "Relire la PR"}
    ).get_json()["id"]

    resp = client.post(f"/tasks/{task_id}/done")
    assert resp.status_code == 200
    assert resp.get_json()["done"] is True


def test_unknown_task(client):
    assert client.get("/tasks/999").status_code == 404


def test_search(client):
    client.post("/tasks", json={"title": "Configurer la CI"})
    client.post("/tasks", json={"title": "Déployer en recette"})

    titles = [
        t["title"]
        for t in client.get("/tasks/search?q=CI").get_json()
    ]
    assert titles == ["Configurer la CI"]


def test_priority(client):
    resp = client.post(
        "/tasks",
        json={"title": "Tâche prioritaire", "priority": "haute"}
    )
    assert resp.status_code == 201
    assert resp.get_json()["priority"] == "haute"

    resp_invalid = client.post(
        "/tasks",
        json={"title": "Tâche invalide", "priority": "invalide"}
    )
    assert resp_invalid.status_code == 400
    assert "Priorité invalide" in resp_invalid.get_json()["error"]


# ============================================================
# TESTS DE SÉCURITÉ - RÉGRESSION
# ============================================================

def test_sql_injection_search(client):
    """
    Une recherche contenant du SQL ne doit pas retourner
    toutes les tâches ni modifier la base de données.
    """
    client.post("/tasks", json={"title": "Tâche confidentielle"})
    client.post("/tasks", json={"title": "Autre tâche"})

    payload = "' OR 1=1 --"
    response = client.get(f"/tasks/search?q={payload}")

    assert response.status_code == 200
    assert response.get_json() == []

    tasks = client.get("/tasks").get_json()
    assert len(tasks) == 2


def test_yaml_safe_loading():
    """
    Vérifie que le chargement YAML ne permet pas
    l'exécution de constructions Python arbitraires.
    """
    malicious_yaml = """
!!python/object/apply:os.system ["echo SECURITY_TEST"]
"""

    with pytest.raises(yaml.YAMLError):
        yaml.safe_load(malicious_yaml)


def test_no_hardcoded_aws_credentials():
    """
    Vérifie que la configuration ne contient pas
    de valeurs AWS sensibles codées en dur.
    """
    config_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "app",
        "config.py"
    )

    with open(config_path, encoding="utf-8") as file:
        content = file.read()

    assert not re.search(
        r'os\.environ\.get\(\s*["\']AWS_ACCESS_KEY_ID["\']\s*,\s*["\'][^"\']+["\']',
        content
    )

    assert not re.search(
        r'os\.environ\.get\(\s*["\']AWS_SECRET_ACCESS_KEY["\']\s*,\s*["\'][^"\']+["\']',
        content
    )


def test_flask_debug_disabled():
    """
    Vérifie que le mode debug n'est pas activé
    dans le point d'entrée de l'application.
    """
    project_root = os.path.dirname(os.path.dirname(__file__))
    wsgi_path = os.path.join(project_root, "wsgi.py")

    with open(wsgi_path, encoding="utf-8") as file:
        content = file.read()

    assert not re.search(r"debug\s*=\s*True", content)


def test_no_default_secret_values():
    """
    Vérifie que les variables de configuration sensibles
    ne possèdent pas de valeurs secrètes par défaut.
    """
    config_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "app",
        "config.py"
    )

    with open(config_path, encoding="utf-8") as file:
        content = file.read()

    sensitive_variables = [
        "SECRET_KEY",
        "STORAGE_ACCESS_ID",
        "STORAGE_SECRET_KEY",
        "AWS_ACCESS_KEY_ID",
        "AWS_SECRET_ACCESS_KEY",
    ]

    for variable in sensitive_variables:
        pattern = (
            rf'os\.environ\.get\(\s*["\']{variable}["\']'
            rf'\s*,\s*["\'][^"\']+["\']'
        )
        assert not re.search(pattern, content), (
            f"Une valeur par défaut sensible existe pour {variable}"
        )


# ============================================================
# TESTS DE VÉRIFICATION DES DÉPENDANCES
# ============================================================

def test_secure_dependency_versions():
    """
    Vérifie les versions minimales corrigées des dépendances.
    """
    from importlib.metadata import version

    from packaging.version import Version

    minimum_versions = {
        "Flask": "3.1.3",
        "Werkzeug": "3.1.9",
        "Jinja2": "3.1.6",
        "requests": "2.33.0",
    }

    for package, minimum in minimum_versions.items():
        installed = Version(version(package))
        assert installed >= Version(minimum), (
            f"{package} est trop ancien : {installed}. "
            f"Version minimale attendue : {minimum}"
        )
