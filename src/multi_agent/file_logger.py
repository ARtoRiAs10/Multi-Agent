"""SharedDataLogger: captures crew task outputs to md/txt/json log files."""
import datetime
import json
import os
import re


class SharedDataLogger:
    def __init__(self, base_filename="shared_data", file_format="md", output_dir="logs"):
        self.file_format = file_format.lower()
        if self.file_format not in ("md", "txt", "json"):
            raise ValueError(f"unsupported log format {self.file_format!r} (use md/txt/json)")
        self.logs = []
        os.makedirs(output_dir, exist_ok=True)
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_base = re.sub(r"[^a-z0-9_]+", "", base_filename.lower()) or "shared_data"
        self.filepath = os.path.join(output_dir, f"{safe_base}_{timestamp}.{self.file_format}")

    @staticmethod
    def _fields(task_output):
        """Accept CrewAI TaskOutput objects or plain dicts (tests/fakes)."""
        if isinstance(task_output, dict):
            return (str(task_output.get("agent_role", "unknown")),
                    str(task_output.get("task_description", "")),
                    str(task_output.get("output", "")))
        agent = getattr(task_output, "agent", None)
        return (str(getattr(agent, "role", "unknown")),
                str(getattr(task_output, "description", "")),
                str(getattr(task_output, "raw_output", "")))

    def log(self, task_output):
        agent_role, task_description, output = self._fields(task_output)
        if self.file_format == "json":
            self.logs.append({"agent_role": agent_role, "task_description": task_description, "output": output})
            return
        formatted = self._format_log(agent_role, task_description, output)
        with open(self.filepath, "a", encoding="utf-8") as f:
            f.write(formatted)

    def _format_log(self, agent_role, task_description, output):
        if self.file_format == "md":
            return (f"### Task Completed: {task_description}\n"
                    f"**Agent:** {agent_role}\n\n"
                    f"**Output:**\n```\n{output}\n```\n\n---\n\n")
        return ("=" * 60 + f"\nTask: {task_description}\nAgent: {agent_role}\n" + "-" * 60 + f"\nOutput:\n{output}\n" + "=" * 60 + "\n")

    def save_json_log(self):
        """Flush buffered JSON logs. (BUGFIX: was encoding='utf-f' — crashed every JSON run.)"""
        if self.file_format == "json" and self.logs:
            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump(self.logs, f, indent=4)
        return self.filepath
