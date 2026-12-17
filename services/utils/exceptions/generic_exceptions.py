
class NoFileAtPath(FileNotFoundError):
    """Raised when an expected file is missing."""
    def __init__(self, path: str):
        self.path = path
        super().__init__(f"No file found at path: {path}")


class IncorrectExtension(ValueError):
    """Raised when a file has the wrong extension."""
    def __init__(self, path: str, expected: str):
        self.path = path
        self.expected = expected
        super().__init__(
            f"File '{path}' has wrong extension. Expected: '{expected}'"
        )


class JSONParseError(Exception):
    """Raised when a JSON file cannot be parsed."""
    def __init__(self, path: str, line: int | None = None,
                 column: int | None = None, original: Exception | None = None):
        self.path = path
        self.line = line
        self.column = column
        self.original = original

        location = ""
        if line is not None:
            location += f" at line {line}"
        if column is not None:
            location += f", column {column}"

        super().__init__(f"{path} -> Error parsing JSON file{location}")