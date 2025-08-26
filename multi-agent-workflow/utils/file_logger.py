import os
import json
import datetime
import re

class SharedDataLogger:
    """
    A logger to capture and store the data shared between agents (task outputs).
    """
    def __init__(self, base_filename="shared_data", file_format='md'):
        """
        Initializes the logger.

        Args:
            base_filename (str): The base name for the log file.
            file_format (str): The desired format ('txt', 'json', 'md').
        """
        self.file_format = file_format.lower()
        self.logs = [] # Used to buffer logs for JSON format

        # Create a safe, timestamped filename
        output_dir = "logs"
        os.makedirs(output_dir, exist_ok=True)
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_base = re.sub(r'[^a-z0-9_]+', '', base_filename.lower())
        self.filepath = os.path.join(output_dir, f"{safe_base}_{timestamp}.{self.file_format}")
        print(f"--- Shared data will be logged to: {self.filepath} ---")

    def log(self, task_output):
        """
        The callback function that will be executed after each task is completed.
        Formats and saves the output of a single task.
        """
        # Extract relevant information from the task output object
        agent_role = task_output.agent.role
        task_description = task_output.description
        output = task_output.raw_output

        if self.file_format == 'json':
            # For JSON, we buffer the logs and write them all at the end
            self.logs.append({
                "agent_role": agent_role,
                "task_description": task_description,
                "output": output
            })
        else:
            # For TXT and MD, we append to the file immediately
            formatted_log = self._format_log(agent_role, task_description, output)
            with open(self.filepath, 'a', encoding='utf-8') as f:
                f.write(formatted_log)

    def _format_log(self, agent_role, task_description, output):
        """Helper to format the log entry based on the file format."""
        if self.file_format == 'md':
            return (
                f"### Task Completed: {task_description}\n"
                f"**Agent:** {agent_role}\n\n"
                f"**Output:**\n"
                f"```\n{output}\n```\n\n---\n\n"
            )
        else: # Plain TXT format
            return (
                f"============================================================\n"
                f"Task: {task_description}\n"
                f"Agent: {agent_role}\n"
                f"------------------------------------------------------------\n"
                f"Output:\n{output}\n"
                f"============================================================\n\n"
            )

    def save_json_log(self):
        """Saves the buffered logs to a JSON file. Call this after the crew finishes."""
        if self.file_format == 'json' and self.logs:
            with open(self.filepath, 'w', encoding='utf-f') as f:
                json.dump(self.logs, f, indent=4)