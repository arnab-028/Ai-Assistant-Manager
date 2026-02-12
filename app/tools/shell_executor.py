import subprocess
from .base_tool import BaseTool

class ShellExecutorTool(BaseTool):
    name = "shell_executor"
    description = "Executes safe shell commands"

    def execute(self, command: str):
        allowed = ["dir", "echo", "cd"]

        base_cmd = command.split()[0]

        if base_cmd not in allowed:
            return "Command not allowed"

        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.stdout
