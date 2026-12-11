"""The weather pack must not need the private outillages dependency (magma-cycling #513)."""

import importlib
import sys


def test_weather_imports_without_outillages(monkeypatch):
    """Beta-testers install magma-cycling-tools without the [infra] extra."""
    monkeypatch.setitem(sys.modules, "outillages", None)
    monkeypatch.setitem(sys.modules, "outillages.nextcloud_talk", None)
    for name in [m for m in sys.modules if m.startswith("magma_cycling_tools")]:
        monkeypatch.delitem(sys.modules, name)
    weather = importlib.import_module("magma_cycling_tools.weather")
    assert hasattr(weather, "get_weather_provider")


def test_data_repo_sync_imports_without_outillages(monkeypatch):
    """The ops module imports too : outillages is only needed when alerting."""
    monkeypatch.setitem(sys.modules, "outillages", None)
    monkeypatch.setitem(sys.modules, "outillages.nextcloud_talk", None)
    monkeypatch.delitem(sys.modules, "magma_cycling_tools.ops.data_repo_sync", raising=False)
    module = importlib.import_module("magma_cycling_tools.ops.data_repo_sync")
    assert module.ALERT_ROOM == "infra-alerts"
