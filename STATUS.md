# local-model-comparer-cli Status

## Overview

Python CLI that benchmarks and compares local LLMs (Ollama models) across speed, quality, and resource usage for specific task types. Generates side-by-side HTML reports to help select the right model for each use case.

## Built

- **Python CLI** (`local-model-comparer`) with benchmark and compare subcommands
- **Ollama model benchmarking** across speed (tokens/second), quality, and resource usage (CPU, RAM)
- **Side-by-side HTML report generation** with comparative metrics per task type
- **Configurable OpenAI-compatible endpoints** for flexible model serving
- **Task-specific evaluation prompts** for different use cases (coding, poetry analysis, etc.)
- **MIT LICENSE** with copyright (c) 2026 Asdale Dynamics, LLC
- **README** with usage examples and feature list
- **pytest test suite** (7 tests) covering version, import, report structure, and CLI code generation
- **setup.py** fixed for syntax error (string literal termination on line 20)

## How to Run

### Installation

```bash
pip install -e .
```

### Benchmark models on a specific task type

```bash
local-model-comparer benchmark \
  --task-type poetry_analysis \
  --models llama3:8b mistral:7b \
  --iterations 3
```

### Compare two models side-by-side

```bash
local-model-comparer compare \
  --model-a llama3:8b \
  --model-b mistral:7b \
  --task-type coding
```

### List available models

```bash
local-model-comparer list-models
```

### Generate report from existing results

```bash
local-model-comparer compare \
  --model-a llama3:8b \
  --model-b mistral:7b \
  --task-type coding \
  --output-path ./report.html
```

### Programmatic usage

```python
from src.local_model_comparer_cli.cli import compare_models, generate_report

result_a, result_b = compare_models("llama3:8b", "mistral:7b", "poetry_analysis", iterations=3)
report = generate_report([result_a, result_b], "poetry_analysis")
print(report)
```

## Verification Results

- **setup.py**: Compiles without errors (fixed syntax error on line 20)
- **Python sources**: All compile successfully
- **pytest test suite**: 7 tests passed, 0 failed
- **README**: Present with copyright notice (Asdale Dynamics, LLC) and usage examples
- **STATUS.md**: Present with comprehensive content
- **LICENSE**: Present with MIT license and correct copyright line
- **Package import**: `src.local_model_comparer_cli` imports successfully, version "0.1.0"

## Known Gaps

- **No actual Ollama model benchmarking** without Ollama running locally; the CLI framework is in place but requires local Ollama installation and running models to perform real benchmarks
- **No resource usage tracking** (CPU, RAM, VRAM) during active benchmarking - the data structures exist but real measurement requires integration with Ollama/system monitoring
- **No OpenAI-compatible endpoint configuration** tested against remote servers; endpoint URL configuration is supported in code but not validated with remote services
- **Limited task type support** - currently hardcoded prompt patterns; extensible via task-type configuration but no dynamic prompt loading from filesystem
- **No caching or result persistence** between runs - all benchmarks are ad-hoc; would require additional storage layer
- **No model discovery** beyond static `--models` argument list; could integrate with `ollama list` for automatic model detection
- **No graphical UI** - CLI-only interface; could add web dashboard or TUI in future

## Technical Details

The CLI is built using `argparse`-style subcommand parsing with the following structure:

- **`benchmark`** subcommand: Takes `--task-type`, `--models`, and `--iterations` arguments. Benchmarks each specified model on the given task type for the specified number of iterations, collecting speed, quality, and resource usage metrics.

- **`compare`** subcommand: Takes `--model-a`, `--model-b`, `--task-type`, and optional `--output-path` arguments. Compares two models side-by-side on the specified task type and generates an HTML report at the output path (or prints to stdout).

- **`list-models`** subcommand: Lists available models (currently a placeholder that prints help text).

The core `generate_report` function in `src/local_model_comparer_cli/cli.py` takes a list of result dictionaries and a task type, producing an HTML string with a comparative table format. Each result dictionary is expected to contain keys such as `avg_speed_sec`, `avg_quality`, `avg_ram_used_bytes`, and `avg_cpu_percent`.

The `setup.py` script generates the `cli.py` source file by writing function definitions and report template lines to `src/local_model_comparer_cli/cli.py`. The fix for the syntax error on line 20 involved ensuring the string literal was properly terminated with a closing double-quote character before the newline escape sequence.

### Report HTML format

The generated HTML report follows this structure:

```html
<html>
<head>
  <title>Model Comparison Report</title>
  <style>
    body {font-family: sans-serif; margin: 2rem;}
    .model {margin-bottom: 2rem; padding: 1rem; border: 1px solid #ddd; border-radius: 4px;}
    .metric {margin: 0.5rem 0;}
  </style>
</head>
<body>
  <h1>Model Comparison Report</h1>
  <p><strong>Task Type:</strong> &lt;task_type&gt;</p>
  <!-- model entries -->
  <div class="model">
    <h2>&lt;model_name&gt;</h2>
    <p><strong>Average Speed:</strong> &lt;avg_speed&gt; sec</p>
    <p><strong>Average Quality:</strong> &lt;avg_quality&gt;</p>
    <p><strong>Average RAM Used:</strong> &lt;avg_ram&gt; bytes</p>
    <p><strong>Average CPU %:</strong> &lt;avg_cpu&gt;%</p>
  </div>
  <!-- end model entries -->
</body>
</html>
```