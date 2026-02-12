from openai import OpenAI
from app.config.settings import OPENAI_API_KEY, MODEL
from app.tools.file_editor import FileEditorTool
from app.tools.shell_executor import ShellExecutorTool
from app.tools.web_search import WebSearchTool

client = OpenAI(api_key=OPENAI_API_KEY)

file_tool = FileEditorTool()
shell_tool = ShellExecutorTool()
web_tool = WebSearchTool()

def run_agent(user_input):
    text = user_input.lower()

    if "create" in text:
        return file_tool.execute("output.txt", user_input)

    elif text.startswith("run"):
        command = user_input.replace("run", "").strip()
        return shell_tool.execute(command)

    elif text.startswith("search"):
        query = user_input.replace("search", "").strip()
        return web_tool.execute(query)

    else:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": user_input}]
        )
        return response.choices[0].message.content
