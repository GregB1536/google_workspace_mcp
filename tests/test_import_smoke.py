"""Smoke test: the entry module and every service module import without credentials."""

import os
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

# Runs in a fresh interpreter, so modules already imported by other tests cannot
# hide a broken import.
IMPORT_SCRIPT = """
import importlib
import socket
import sys

attempts = []

def refuse(*args, **kwargs):
    attempts.append(args)
    raise OSError("network is disabled in the import smoke test")

socket.socket.connect = socket.socket.connect_ex = socket.getaddrinfo = refuse

import main

for module in main.SERVICE_MODULES.values():
    importlib.import_module(module)

assert not attempts, f"import tried to use the network: {attempts}"
# main may redirect sys.stdout while it is imported, so write to the real one.
sys.__stdout__.write(f"imported {len(main.SERVICE_MODULES)} services")
"""


def test_entry_and_service_modules_import_without_credentials(tmp_path):
    # Built from scratch: no Google variables, an empty home, and neither the
    # repo's .env nor its client_secret.json is read.
    env = {
        "HOME": str(tmp_path),
        "USERPROFILE": str(tmp_path),
        "PYTHON_DOTENV_DISABLED": "1",
        "GOOGLE_CLIENT_SECRET_PATH": str(tmp_path / "no_client_secret.json"),
    }
    if "SYSTEMROOT" in os.environ:  # Windows cannot start Python without it
        env["SYSTEMROOT"] = os.environ["SYSTEMROOT"]

    result = subprocess.run(
        [sys.executable, "-c", IMPORT_SCRIPT],
        cwd=REPO_ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
    )

    assert result.returncode == 0, result.stderr
    assert result.stdout.startswith("imported ")
