class QueryAST:
    """
    Abstract Syntax Tree representation
    for ChronoDB queries.
    """

    def __init__(
        self,
        command,
        entity=None,
        variable=None,
        start=None,
        end=None,
        time=None
    ):

        self.command = command
        self.entity = entity
        self.variable = variable
        self.start = start
        self.end = end
        self.time = time

    def to_dict(self):

        return {
            "command": self.command,
            "entity": self.entity,
            "variable": self.variable,
            "start": self.start,
            "end": self.end,
            "time": self.time
        }

    def __repr__(self):

        return (
            f"QueryAST("
            f"command={self.command}, "
            f"entity={self.entity}, "
            f"variable={self.variable}"
            f")"
        )