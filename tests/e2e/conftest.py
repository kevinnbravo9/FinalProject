import os
import subprocess
import sys
import time
from urllib.request import urlopen

import pytest

from app.database import Base


@pytest.fixture(scope="session")
def app_url(test_engine):
    url = "http://127.0.0.1:8000"

    env = os.environ.copy()
    env["DATABASE_URL"] = os.environ["TEST_DATABASE_URL"]

    server = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "uvicorn",
            "app.main:app",
            "--host",
            "127.0.0.1",
            "--port",
            "8000"
        ],
        env=env
    )

    try:
        for _ in range(30):
            if server.poll() is not None:
                raise RuntimeError("Test server stopped.")

            try:
                with urlopen(f"{url}/health", timeout=1) as response:
                    if response.status == 200:
                        break
            except OSError:
                time.sleep(1)
        else:
            raise RuntimeError("Test server did not start.")

        yield url

    finally:
        server.terminate()
        server.wait(timeout=10)


@pytest.fixture(autouse=True)
def reset_database(test_engine):
    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    yield

    Base.metadata.drop_all(bind=test_engine)
