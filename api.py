"""JSON API: /api/articles."""
from flask import Blueprint, current_app, jsonify, request, url_for

from . import repository
from .validators import validate_article

bp = Blueprint("api", __name__, url_prefix="/api")


def _article_dict(row):
    return {
        "id": row["id"],
        "title": row["title"],
        "body": row["body"],
        "created_at": row["created_at"],
        "updated_at": row["updated_at"],
        "url": url_for("api.get_article", article_id=row["id"]),
    }


def error_response(message, status, details=None):
    payload = {"error": message}
    if details:
        payload["details"] = details
    return jsonify(payload), status


def _read_fields():
    """Возвращает (title, body, errors) из JSON-тела запроса."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return None, None, {"json": "Ожидается JSON-объект в теле запроса."}
    title, body = data.get("title"), data.get("body")
    title = title.strip() if isinstance(title, str) else ""
    body = body.strip() if isinstance(body, str) else ""
    errors = validate_article(
        title, body, current_app.config["TITLE_MAX"], current_app.config["BODY_MAX"]
    )
    return title, body, errors


@bp.get("/articles")
def list_articles():
    return jsonify([_article_dict(r) for r in repository.get_all()])


@bp.get("/articles/<int:article_id>")
def get_article(article_id):
    row = repository.get_by_id(article_id)
    if row is None:
        return error_response("Статья не найдена.", 404)
    return jsonify(_article_dict(row))


@bp.post("/articles")
def create_article():
    title, body, errors = _read_fields()
    if errors:
        return error_response("Некорректные данные.", 400, errors)
    new_id = repository.create(title, body)
    resp = jsonify(_article_dict(repository.get_by_id(new_id)))
    resp.status_code = 201
    resp.headers["Location"] = url_for("api.get_article", article_id=new_id)
    return resp


@bp.put("/articles/<int:article_id>")
def update_article(article_id):
    if repository.get_by_id(article_id) is None:
        return error_response("Статья не найдена.", 404)
    title, body, errors = _read_fields()
    if errors:
        return error_response("Некорректные данные.", 400, errors)
    repository.update(article_id, title, body)
    return jsonify(_article_dict(repository.get_by_id(article_id)))
