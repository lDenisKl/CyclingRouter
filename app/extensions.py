from contextlib import contextmanager
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

_Session = None


def init_db(app) -> None:
    global _Session
    url = app.config.get("DATABASE_URL")
    if not url:
        return
    engine = create_engine(
        url,
        pool_pre_ping=app.config["SQLALCHEMY_POOL_PRE_PING"],
        pool_size=app.config["SQLALCHEMY_POOL_SIZE"],
        max_overflow=app.config["SQLALCHEMY_MAX_OVERFLOW"],
    )
    _Session = sessionmaker(bind=engine)


@contextmanager
def get_session():
    if _Session is None:
        raise RuntimeError("Database not initialised — DATABASE_URL missing?")
    s = _Session()
    try:
        yield s
    finally:
        s.close()
