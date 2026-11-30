"""Pruebas unitarias de la aplicación AppSegura.

@file test_main.py
@brief Pruebas ejecutadas por la etapa Test del pipeline de Jenkins.
"""
import main


def test_index():
    """La ruta raíz responde 200 y contiene el mensaje esperado."""
    client = main.app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json()["estado"] == "ok"


def test_health():
    """El health check indica que el servicio está arriba."""
    client = main.app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "UP"


def test_metrics():
    """El endpoint /metrics expone el contador http_requests_total."""
    client = main.app.test_client()
    response = client.get("/metrics")
    assert response.status_code == 200
    assert "http_requests_total" in response.get_data(as_text=True)
