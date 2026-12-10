from sqlalchemy import inspect, text

from app import database
from app import database_init


def test_database_session(test_engine, monkeypatch):
    testing_session = database.get_sessionmaker(test_engine)

    monkeypatch.setattr(
        database, "SessionLocal", testing_session
    )

    dependency = database.get_db()
    session = next(dependency)

    try:
        name = session.execute(
            text("SELECT current_database()")
        ).scalar()

        assert name == "final_project_test_db"
    finally:
        dependency.close()


def test_database_session_closes(test_engine, monkeypatch):
    testing_session = database.get_sessionmaker(test_engine)
    session = testing_session()
    closed = []

    original_close = session.close

    def close_session():
        closed.append(True)
        original_close()

    monkeypatch.setattr(session, "close", close_session)
    monkeypatch.setattr(
        database, "SessionLocal", lambda: session
    )

    dependency = database.get_db()

    assert next(dependency) is session

    dependency.close()

    assert closed == [True]


def test_database_initialization(test_engine, monkeypatch):
    monkeypatch.setattr(
        database_init, "engine", test_engine
    )

    database.Base.metadata.drop_all(bind=test_engine)

    try:
        database_init.init_db()

        tables = inspect(test_engine).get_table_names()

        assert "users" in tables
        assert "calculations" in tables
    finally:
        database.Base.metadata.drop_all(bind=test_engine)


def test_database_initialization_can_run_twice(
    test_engine, monkeypatch
):
    monkeypatch.setattr(
        database_init, "engine", test_engine
    )

    try:
        database_init.init_db()
        database_init.init_db()

        tables = inspect(test_engine).get_table_names()

        assert "users" in tables
        assert "calculations" in tables
    finally:
        database.Base.metadata.drop_all(bind=test_engine)


def test_database_command_line_initialization(
    test_engine, monkeypatch
):
    import runpy
    import sys

    monkeypatch.setattr(
        database, "engine", test_engine
    )

    monkeypatch.delitem(
        sys.modules, "app.database_init", raising=False
    )

    database.Base.metadata.drop_all(bind=test_engine)

    try:
        runpy.run_module(
            "app.database_init",
            run_name="__main__"
        )

        tables = inspect(test_engine).get_table_names()

        assert "users" in tables
        assert "calculations" in tables
    finally:
        database.Base.metadata.drop_all(bind=test_engine)
