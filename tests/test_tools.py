from app.tools.file_editor import FileEditorTool

def test_file_creation():
    tool = FileEditorTool()
    result = tool.execute("test.txt", "Hello Test")
    assert "created successfully" in result
