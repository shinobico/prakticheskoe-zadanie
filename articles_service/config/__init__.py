"""Настройка приложения: конфигурация, база данных, сборка Flask-приложения."""
from flask import Flask, jsonify, render_template, request

from . import database
from .settings import Config


def create_app(config_object=Config):
    # static_folder=None: статика лежит в articles/static и отдаётся через blueprint
    app = Flask(__name__, static_folder=None)
    app.config.from_object(config_object)

    database.init_app(app)

    from articles.api import bp as api_bp
    from articles.routes import bp as pages_bp
    app.register_blueprint(pages_bp)
    app.register_blueprint(api_bp)

    @app.errorhandler(404)
    def not_found(_e):
        if request.path.startswith("/api/"):
            return jsonify({"error": "Не найдено."}), 404
        return render_template("errors/404.html"), 404

    @app.errorhandler(405)
    def method_not_allowed(e):
        if request.path.startswith("/api/"):
            return jsonify({"error": "Метод не поддерживается."}), 405
        return e

    return app
