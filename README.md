# local-model-comparer-cli

Copyright (c) 2026 Asdale Dynamics, LLC

Python CLI that benchmarks and compares local LLMs (Ollama models) across speed, quality, and resource usage for specific task types. Generates side-by-side reports, helps select the right model for each use case.

## Usage

```bash
# Install
pip install -e .

# Benchmark models on a specific task type
local-model-comparer benchmark --task-type poetry_analysis --models llama3:8b mistral:7b --iterations 3

# Compare two models side-by-side and open report
local-model-comparer compare --model-a llama3:8b --model-b mistral:7b --task-type coding

# List available models
local-model-comparer list-models
```

## Features

- Benchmark Ollama models across speed, quality, and resource usage
- Generate side-by-side HTML reports
- Configurable OpenAI-compatible endpoints
- Task-specific evaluation prompts
- Resource usage tracking (CPU, RAM, VRAM)
- Model selection guidance per use case