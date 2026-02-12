from .base_tool import BaseTool

class FileEditorTool(BaseTool):
    name = "file_editor"
    description = "Creates or edits files"

    def execute(self, file_path: str, content: str):
        with open(file_path, "w") as f:
            f.write(content)
        return f"{file_path} created successfully"
