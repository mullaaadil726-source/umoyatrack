"""Errors raised by the service layer."""


class ValidationError(Exception):
    """Input was not acceptable; errors maps field name to message."""

    def __init__(self, errors):
        super().__init__("; ".join(errors.values()))
        self.errors = errors


class RuleError(Exception):
    """A business rule refused the action (for example a status change)."""
