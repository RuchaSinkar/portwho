from types import SimpleNamespace

import psutil
from typer.testing import CliRunner

from portwho import app

runner = CliRunner()

def fake_connection():
    return SimpleNamespace(status=psutil.CONN_LISTEN,
                           laddr=SimpleNamespace(port=8000), pid=123)

def test_free_port(monkeypatch):
    monkeypatch.setattr(psutil, "net_connections", lambda kind: [])
    result = runner.invoke(app, ["8000"])
    assert "looks free" in result.output

def test_saying_no_does_not_stop(monkeypatch):
    stopped = []
    process = SimpleNamespace(pid=123, name=lambda: "demo",
                              terminate=lambda: stopped.append(True))
    monkeypatch.setattr(psutil, "net_connections",
                        lambda kind: [fake_connection()])
    monkeypatch.setattr(psutil, "Process", lambda pid: process)
    runner.invoke(app, ["8000", "--kill"], input="n\n")
    assert stopped == []