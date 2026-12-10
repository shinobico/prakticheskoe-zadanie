import os

CONFIG_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    DATABASE = os.path.join(CONFIG_DIR, "data", "articles.db")
    TITLE_MAX = 200
    BODY_MAX = 20000
