# memory_manager.py
import json
from pathlib import Path

class MemoryManager:
    """
    Sliding window memory in RAM (recent N messages)
    Full log persisted to disk for long-term storage.
    """

    def __init__(self, max_messages=8, save_dir="memory"):
        self.max_messages = max_messages
        self.save_dir = Path(save_dir)
        self.save_dir.mkdir(exist_ok=True)
        self.memory = {}  # { idol_name: [recent messages] }

    # ----------------------------------------------------------
    # Load memory from disk
    # ----------------------------------------------------------

    def load(self, idol_name):
        filepath = self.save_dir / f"{idol_name}.json"
        if filepath.exists():
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.memory[idol_name] = data.get("recent", [])
        else:
            self.memory[idol_name] = []



    # ----------------------------------------------------------
    # Save a new message (RAM + full log file)
    # ----------------------------------------------------------

    def save(self, idol_name, new_message):
        """
        Add a new message to:
          ✓ full_log (disk)
          ✓ recent sliding window memory (RAM)
        """

        path = self.save_dir / f"{idol_name}.json"

        # Load existing log
        if path.exists():
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
        else:
            data = {"full_log": [], "recent": []}

        # ---- Update full log ----
        data["full_log"].append(new_message)

        # ---- Update recent messages (RAM sliding window) ----
        recent = data["recent"]
        recent.append(new_message)

        # enforce sliding window:
        # KEEP LAST max_messages only
        if len(recent) > self.max_messages:
            recent = recent[-self.max_messages:]

        data["recent"] = recent
        self.memory[idol_name] = recent  # sync RAM

        # ---- Write updated log back to disk ----
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    # ----------------------------------------------------------
    # Access recent memory
    # ----------------------------------------------------------

    def get(self, idol_name):
        return self.memory.get(idol_name, [])
