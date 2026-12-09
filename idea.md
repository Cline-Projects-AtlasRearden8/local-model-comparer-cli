Problem: A community college instructor wants to use a local LLM for educational purposes but has no way to know if Llama 3 8B or Mistral 7B will be faster on their MacBook Air or produce better answers for poetry analysis. They currently download a model, try it for 5 minutes, and either abandon it or keep it based on gut feeling, wasting hours across multiple models.

Who: AI enthusiasts, developers, and small-team users who need to select the right local LLM model for their specific task but lack time/technical bandwidth for thorough comparison.

Today: They manually benchmark models using ad-hoc prompts, check `ollama run` performance manually, or rely on generic leaderboards that don't reflect their task type or hardware. This is slow, inconsistent, and often results in choosing a model that's either too slow or underperforming for their needs.

Alternatives:
1. Ollama's model menu — lacks systematic task-type comparison and resource tracking
2. LMSYS Org benchmarks — are online-only, not task-specific, and don't reflect local hardware constraints

Why this wins: Task-specific benchmarks for common task types (coding, analysis, creative writing), side-by-side HTML reports, real resource usage (CPU, RAM, VRAM) tracking, configurable OpenAI-compatible endpoints for flexibility.

VERDICT: BUILD