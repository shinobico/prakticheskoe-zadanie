"""Проверка данных формы статьи."""


def validate_article(title, body, title_max, body_max):
    errors = {}
    if not title:
        errors["title"] = "Введите заголовок."
    elif len(title) > title_max:
        errors["title"] = f"Заголовок не длиннее {title_max} символов."
    if not body:
        errors["body"] = "Введите текст статьи."
    elif len(body) > body_max:
        errors["body"] = f"Текст не длиннее {body_max} символов."
    return errors
