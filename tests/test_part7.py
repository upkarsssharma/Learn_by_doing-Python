"""Student smoke tests for Part VII (Ch. 53–62): REST APIs & Flask."""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent


def _run(rel: str) -> str:
    proc = subprocess.run(
        [sys.executable, str(ROOT / rel)],
        capture_output=True, text=True, check=True,
    )
    return proc.stdout


def test_flask_basics_and_crud():
    assert "chai-api" in _run("code/ch53/01_hello_flask.py")
    assert "404 JSON" in _run("code/ch53/02_routes_responses.py")
    assert "POST ok  : 201" in _run("code/ch54/01_users_crud.py")
    assert "DELETE 1 : 204" in _run("code/ch54/02_update_delete.py")


def test_templates_uploads_blueprints():
    assert "Chai Point Demo" in _run("code/ch55/01_jinja_template.py")
    assert "EXE bad: 415" in _run("code/ch55/02_file_upload.py")
    assert "101" in _run("code/ch56/01_blueprints_factory.py")
    assert "item-6" in _run("code/ch56/02_hooks_pagination.py")


def test_security_testing_swagger_cache():
    assert "No key  : 401" in _run("code/ch57/01_api_key_auth.py")
    assert "Viewer: 403" in _run("code/ch57/02_role_headers.py")
    assert "passed!" in _run("code/ch58/01_pytest_flask_demo.py")
    assert "Contract verified" in _run("code/ch58/02_api_contract_test.py")
    assert "Kirana Demo API" in _run("code/ch59/01_swagger_restx.py")
    assert "Bad qty: 400" in _run("code/ch59/02_restx_validation.py")
    assert "calls: 1" in _run("code/ch60/01_flask_caching.py").replace("'", "")
    assert "Same result?: True" in _run("code/ch60/02_perf_tips.py")


def test_ml_api_and_deploy():
    assert "loan_demo_model.joblib" in _run("code/ch61/01_train_save_model.py")
    assert "approved': True" in _run("code/ch61/02_serve_ml_api.py")
    assert "Ready for gunicorn" in _run("code/ch62/01_prod_entry.py")
    assert "app.yaml" in _run("code/ch62/02_verify_deploy_files.py")


def test_part7_solutions():
    assert "Gwalior!" in _run("solutions/ch53/ex01_greet_route.py")
    assert "201" in _run("solutions/ch54/ex01_tasks_post.py")
    assert "sales_Q1.csv" in _run("solutions/ch55/ex01_check_ext.py")
    assert "5" in _run("solutions/ch56/ex01_users_bp.py")
    assert "True False" in _run("solutions/ch57/ex01_check_key.py")
    assert "42" in _run("solutions/ch58/ex01_test_mul.py")
    assert "/ping" in _run("solutions/ch59/ex01_swagger_paths.py")
    assert "after clear" in _run("solutions/ch60/ex01_cache_clear.py")
    assert "[0, 1]" in _run("solutions/ch61/ex01_predict_batch.py")
    assert "debug=False" in _run("solutions/ch62/ex01_env_check.py")
