#!/usr/bin/env python3
"""Aplicación Flask de ejemplo para la Formativa N3 de OCY1102.

@file main.py
@brief Servicio web con métricas Prometheus, logging y documentación Doxygen.
@author Martina Norambuena
@date 30 de noviembre de 2026
"""
import logging
import random

from flask import Flask, jsonify, request
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("appsegura")

REQUESTS = Counter(
    "http_requests_total",
    """Total de peticiones HTTP atendidas.

    @brief Contador PromQL usado en los dashboards de Grafana.
    """,
    ["method", "endpoint", "code"],
)
ERRORS = Counter("http_errors_total", "Total de errores simulados", ["endpoint"])


@app.route("/")
def index():
    """Devuelve información básica del servicio.

    @return Respuesta JSON con el mensaje de bienvenida.
    """
    REQUESTS.labels(request.method, "/", "200").inc()
    logger.info("Peticion a la ruta raiz")
    return jsonify({"mensaje": "AppSegura - Formativa N3", "estado": "ok"})


@app.route("/health")
def health():
    """Comprueba el estado del servicio.

    @return JSON con el campo status en UP.
    """
    REQUESTS.labels(request.method, "/health", "200").inc()
    return jsonify({"status": "UP", "service": "appsegura"})


@app.route("/work")
def work():
    """Simula trabajo y errores ocasionales para generar logs y métricas.

    @return JSON con un valor aleatorio o un error 500 simulado.
    """
    if random.random() < 0.25:
        REQUESTS.labels(request.method, "/work", "500").inc()
        ERRORS.labels("/work").inc()
        logger.error("Error simulado al procesar /work")
        return jsonify({"error": "Error simulado"}), 500
    REQUESTS.labels(request.method, "/work", "200").inc()
    logger.info("Peticion /work procesada correctamente")
    return jsonify({"ok": True, "valor": random.randint(1, 100)})


@app.route("/metrics")
def metrics():
    """Expone las métricas en formato Prometheus.

    @return Cuerpo de métricas y Content-Type de Prometheus.
    """
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
