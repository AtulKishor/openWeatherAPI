class ValidationError(Exception):
    def __init__(self, text, status_code) -> None:
        super().__init__(text)
        self.status_code = status_code
        