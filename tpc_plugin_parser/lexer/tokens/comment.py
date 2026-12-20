"""Class to hold the comment token."""

from dataclasses import dataclass

from tpc_plugin_parser.lexer.utilities.token_name import TokenName


@dataclass(frozen=True)
class Comment:
    """Dataclass to hold a comment."""

    line_number: int
    content: str
    token_name: str = TokenName.COMMENT.value

    def __str__(self) -> str:
        """
        String representation of the comment.

        Returns:
            str: String representation of the comment.
        """
        return f"{self.content}"
