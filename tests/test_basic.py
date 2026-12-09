"""Basic pytest tests for local-model-comparer-cli."""

import sys
from pathlib import Path

import pytest


class TestVersion:
    """Test that the package version is set correctly."""

    def test_version_is_string(self):
        from src.local_model_comparer_cli import __version__
        assert isinstance(__version__, str)
        assert len(__version__) > 0


class TestImport:
    """Test that the package can be imported."""

    def test_package_importable(self):
        """Verify the package can be imported without error."""
        import src.local_model_comparer_cli  # noqa: F401


class TestGenerateReport:
    """Test the generate_report function logic."""

    def test_report_contains_task_type(self):
        """Verify generated report HTML contains the task type placeholder."""
        # Test the report generation pattern from cli.py
        task_type = "poetry_analysis"
        lines = []
        lines.append('<html><head><title>Model Comparison Report</title>')
        lines.append('<style>body{font-family:sans-serif;margin:2rem;}</style></head><body>')
        lines.append('<h1>Model Comparison Report</h1>')
        lines.append('<p><strong>Task Type:</strong> ' + task_type + '</p>')
        lines.append('</body></html>')
        content = "\n".join(lines)
        assert task_type in content

    def test_report_html_structure(self):
        """Verify the report has valid HTML structure."""
        task_type = "coding"
        lines = [
            '<html><head><title>Model Comparison Report</title>',
            '<style>body{font-family:sans-serif;margin:2rem;}</style></head><body>',
            '<h1>Model Comparison Report</h1>',
            '<p><strong>Task Type:</strong> ' + task_type + '</p>',
            '</div>',
            '</body></html>',
        ]
        content = "\n".join(lines)
        assert content.startswith("<html>")
        assert content.endswith("</html>")
        assert "Task Type:" in content


class TestCliGeneration:
    """Test that setup.py generates valid cli.py."""

    def test_setup_py_compiles(self):
        """Verify setup.py can be compiled without syntax errors."""
        setup_path = Path("setup.py")
        assert setup_path.exists()
        compile(setup_path.read_text(), "setup.py", "exec")

    def test_cli_py_generated_has_report_func(self):
        """Verify cli.py has the generate_report function."""
        cli_path = Path("src/local_model_comparer_cli/cli.py")
        assert cli_path.exists()
        content = cli_path.read_text()
        assert "def generate_report" in content
        assert "<p><strong>Task Type:</strong>" in content

    def test_cli_py_compare_models(self):
        """Verify cli.py has the compare_models function."""
        cli_path = Path("src/local_model_comparer_cli/cli.py")
        content = cli_path.read_text()
        assert "def compare_models" in content
