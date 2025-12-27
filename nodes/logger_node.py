import json
import time


class Logger:
    def __init__(self, path=None):
        self.path = path or f"debate_log_{int(time.time())}.jsonl"

    def log(self, node, input_data, output_data):
        event = {
            "timestamp": time.time(),
            "node": node,
            "input": input_data,
            "output": output_data
        }

        with open(self.path, "a") as f:
            f.write(json.dumps(event) + "\n")
