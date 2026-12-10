"""Маршруты: /articles, /articles/create, /articles/<id>/edit."""
from flask import Blueprint, abort, current_app, redirect, render_template, request, url_for

from . import repository
from .validators import validate_article

bp = Blueprint(
    "articles", __name__,
    template_folder="templates", static_folder="static", static_url_path="/static",
)


def _get_or_404(article_id):
    article = repository.get_by_id(article_id)
    if article is None:
        abort(404)
    return article


def _read_form():
    return request.form.get("title", "").strip(), request.form.get("body", "").strip()


def _render_form(heading, title, body, errors, cancel_url):
    html = render_template(
        "articles/form.html",
        heading=heading, title=title, body=body, errors=errors, cancel_url=cancel_url,
        title_max=current_app.config["TITLE_MAX"], body_max=current_app.config["BODY_MAX"],
    )
    return html, (400 if errors else 200)


@bp.route("/")
def index():
    return redirect(url_for("articles.list_articles"))


@bp.route("/articles")
def list_articles():
    return render_template("articles/list.html", articles=repository.get_all())


@bp.route("/articles/<int:article_id>")
def view_article(article_id):
    return render_template("articles/view.html", article=_get_or_404(article_id))


@bp.route("/articles/create", methods=["GET", "POST"])
def create_article():
    title, body, errors = "", "", {}
    if request.method == "POST":
        title, body = _read_form()
        errors = validate_article(
            title, body, current_app.config["TITLE_MAX"], current_app.config["BODY_MAX"]
        )
        if not errors:
            new_id = repository.create(title, body)
            return redirect(url_for("articles.view_article", article_id=new_id))
    return _render_form("Новая статья", title, body, errors, url_for("articles.list_articles"))


@bp.route("/articles/<int:article_id>/edit", methods=["GET", "POST"])
def edit_article(article_id):
    article = _get_or_404(article_id)
    title, body, errors = article["title"], article["body"], {}
    if request.method == "POST":
        title, body = _read_form()
        errors = validate_article(
            title, body, current_app.config["TITLE_MAX"], current_app.config["BODY_MAX"]
        )
        if not errors:
            repository.update(article_id, title, body)
            return redirect(url_for("articles.view_article", article_id=article_id))
    return _render_form(
        "Редактирование статьи", title, body, errors,
        url_for("articles.view_article", article_id=article_id),
    )
