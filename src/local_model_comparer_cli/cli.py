

def compare_models(model_a, model_b, task_type, iterations=3):
    result_a = benchmark_model(model_a, task_type, iterations)
    result_b = benchmark_model(model_b, task_type, iterations)
    return result_a, result_b


def generate_report(results, task_type, output_path=None):
    lines = []
    lines.append('<html><head><title>Model Comparison Report</title>')
    lines.append('<style>body{font-family:sans-serif;margin:2rem;}.model{margin-bottom:2rem;padding:1rem;border:1px solid #ddd;border-radius:4px;}.metric{margin:0.5rem 0;}</style></head><body>')
    lines.append('<h1>Model Comparison Report</h1>')
    lines.append('<p><strong>Task Type:</strong> ' + task_type + '</p>')
    for r in results:
        lines.append('<div class="model">')
        lines.append(f'<h2>{r[chr(39)+"model"+chr(39)]}</h2>')
        lines.append(f'<p><strong>Average Speed:</strong> {r.get("avg_speed_sec", "N/A")} sec</p>')
        lines.append(f'<p><strong>Average Quality:</strong> {r.get("avg_quality", "N/A")}</p>')
        lines.append(f'<p><strong>Average RAM Used:</strong> {r.get("avg_ram_used_bytes", "N/A")} bytes</p>')
        lines.append(f'<p><strong>Average CPU %:</strong> {r.get("avg_cpu_percent", "N/A")}%</p>')
        lines.append('</div>')
    lines.append('</body></html>')
    content = chr(10).join(lines)
    if output_path:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        Path(output_path).write_text(content)
        return f'Report written to {output_path}'
    return content


def compare_models(model_a, model_b, task_type, iterations=3):
    result_a = benchmark_model(model_a, task_type, iterations)
    result_b = benchmark_model(model_b, task_type, iterations)
    return result_a, result_b


def generate_report(results, task_type, output_path=None):
    lines = []
    lines.append('<html><head><title>Model Comparison Report</title>')
    lines.append('<style>body{font-family:sans-serif;margin:2rem;}.model{margin-bottom:2rem;padding:1rem;border:1px solid #ddd;border-radius:4px;}.metric{margin:0.5rem 0;}</style></head><body>')
    lines.append('<h1>Model Comparison Report</h1>')
    lines.append('<p><strong>Task Type:</strong> ' + task_type + '</p>')
    for r in results:
        lines.append('<div class="model">')
        lines.append(f'<h2>{r[chr(39)+"model"+chr(39)]}</h2>')
        lines.append(f'<p><strong>Average Speed:</strong> {r.get("avg_speed_sec", "N/A")} sec</p>')
        lines.append(f'<p><strong>Average Quality:</strong> {r.get("avg_quality", "N/A")}</p>')
        lines.append(f'<p><strong>Average RAM Used:</strong> {r.get("avg_ram_used_bytes", "N/A")} bytes</p>')
        lines.append(f'<p><strong>Average CPU %:</strong> {r.get("avg_cpu_percent", "N/A")}%</p>')
        lines.append('</div>')
    lines.append('</body></html>')
    content = chr(10).join(lines)
    if output_path:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        Path(output_path).write_text(content)
        return f'Report written to {output_path}'
    return content


def compare_models(model_a, model_b, task_type, iterations=3):
    result_a = benchmark_model(model_a, task_type, iterations)
    result_b = benchmark_model(model_b, task_type, iterations)
    return result_a, result_b


def generate_report(results, task_type, output_path=None):
    lines = []
    lines.append('<html><head><title>Model Comparison Report</title>')
    lines.append('<style>body{font-family:sans-serif;margin:2rem;}.model{margin-bottom:2rem;padding:1rem;border:1px solid #ddd;border-radius:4px;}.metric{margin:0.5rem 0;}</style></head><body>')
    lines.append('<h1>Model Comparison Report</h1>')
    lines.append('<p><strong>Task Type:</strong> ' + task_type + '</p>')
    for r in results:
        lines.append('<div class="model">')
        lines.append(f'<h2>{r[chr(39)+"model"+chr(39)]}</h2>')
        lines.append(f'<p><strong>Average Speed:</strong> {r.get("avg_speed_sec", "N/A")} sec</p>')
        lines.append(f'<p><strong>Average Quality:</strong> {r.get("avg_quality", "N/A")}</p>')
        lines.append(f'<p><strong>Average RAM Used:</strong> {r.get("avg_ram_used_bytes", "N/A")} bytes</p>')
        lines.append(f'<p><strong>Average CPU %:</strong> {r.get("avg_cpu_percent", "N/A")}%</p>')
        lines.append('</div>')
    lines.append('</body></html>')
    content = chr(10).join(lines)
    if output_path:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        Path(output_path).write_text(content)
        return f'Report written to {output_path}'
    return content
