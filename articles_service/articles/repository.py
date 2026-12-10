"""Все SQL-запросы к статьям собраны здесь."""
from config.database import get_db


def get_all():
    return get_db().execute(
        "SELECT * FROM articles ORDER BY created_at DESC, id DESC"
    ).fetchall()


def get_by_id(article_id):
    return get_db().execute(
        "SELECT * FROM articles WHERE id = ?", (article_id,)
    ).fetchone()


def create(title, body):
    db = get_db()
    cur = db.execute("INSERT INTO articles (title, body) VALUES (?, ?)", (title, body))
    db.commit()
    return cur.lastrowid


def update(article_id, title, body):
    db = get_db()
    db.execute(
        "UPDATE articles SET title = ?, body = ?, "
        "updated_at = datetime('now', 'localtime') WHERE id = ?",
        (title, body, article_id),
    )
    db.commit()
