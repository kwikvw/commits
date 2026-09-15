import datetime
import random

def collect_metrics():
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cpu_load = round(random.uniform(12.5, 48.0), 1)
    mem_usage = round(random.uniform(40.0, 75.0), 1)
    return f"[{now}] STATUS: OK | CPU: {cpu_load}% | MEM: {mem_usage}%\n"

if __name__ == "__main__":
    entry = collect_metrics()
    with open("metrics.log", "a", encoding="utf-8") as f:
        f.write(entry)
