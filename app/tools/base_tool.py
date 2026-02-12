class BaseTool:
    name = ""
    description = ""

    def execute(self, **kwargs):
        raise NotImplementedError
