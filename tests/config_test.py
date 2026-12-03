import logging
from pathlib import Path

import pytest
import typer

from template_python import cli, config


def test_default_config_uses_example_until_local_config_exists(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setattr(config, "CONFIG_DIR", tmp_path)
    (tmp_path / "example_config.yaml").write_text("", encoding="utf-8")
    assert config.parse_and_validate_configs() is None

    (tmp_path / "config.yaml").write_text("value: local\n", encoding="utf-8")
    assert config.parse_and_validate_configs() is not None


def test_cli_keeps_config_values_out_of_logs(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    monkeypatch.setattr(config, "CONFIG_DIR", tmp_path)
    monkeypatch.setattr(cli, "init_logger", lambda **kwargs: None)

    class ConfigWithToken(config.Config):
        token: str

    monkeypatch.setattr(config, "Config", ConfigWithToken)
    local_file = tmp_path / "config.yaml"
    local_file.write_text("token: private-test-value\n", encoding="utf-8")
    with caplog.at_level(logging.INFO):
        cli.main(log_to_file=False)
    assert "Configuration loaded." in caplog.text
    assert "private-test-value" not in caplog.text

    local_file.write_text("token: [private-test-value]\n", encoding="utf-8")
    with pytest.raises(typer.Exit):
        cli.main(log_to_file=False)
    assert "Invalid configuration" in caplog.text
    assert "private-test-value" not in caplog.text
