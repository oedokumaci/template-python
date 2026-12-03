"""Command line application module."""

import logging

import typer
import yaml
from pydantic import ValidationError

from template_python.config import parse_and_validate_configs
from template_python.utils import init_logger

app = typer.Typer(pretty_exceptions_show_locals=False)
log_to_file_option = typer.Option(True, help="Whether to enable saving logs to a file.")


@app.command()
def main(log_to_file: bool = log_to_file_option) -> None:
    """CLI for template-python."""
    init_logger(log_to_file=log_to_file)
    try:
        config = parse_and_validate_configs()
    except (TypeError, ValidationError, yaml.YAMLError):
        logging.error("Invalid configuration. Check the YAML syntax and field types.")
        raise typer.Exit(1) from None

    if config is not None:
        logging.info("Configuration loaded.")
    else:
        logging.info("Config file is empty.")
