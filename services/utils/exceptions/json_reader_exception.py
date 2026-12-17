class JSONParseError(Exception):
    def __init__(self, path: str, line: int= None, column: int= None):
        self.path = path
        self.message = "Error occured while parsing JSON file"
        if line:
            self.message += f" at line {line}"
        if column:
            self.message += f" at column {column}"
        super().__init__(self.message)

    def __str__(self):
        return f"{self.path} -> {self.message}"