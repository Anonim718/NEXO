"""JSON-lines local simulator. No network or device access."""
import json
import sys
from .core import ArmSim

def main():
    sim = ArmSim()
    for line in sys.stdin:
        if line.strip().lower() in {"sair", "exit"}:
            break
        try:
            cmd = json.loads(line)
            result = sim.execute(cmd)
        except (ValueError, RecursionError):
            result = sim.reject("invalid_json")
        print(json.dumps(result, ensure_ascii=False, allow_nan=False), flush=True)

if __name__ == "__main__":
    main()
