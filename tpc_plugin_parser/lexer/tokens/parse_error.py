"""Class to hold a parse error token."""

from dataclasses import dataclass

from tpc_plugin_parser.lexer.utilities.token_name import TokenName


@dataclass(frozen=True)
class ParseError:
    """Dataclass to hold sparse errors."""

    line_number: int
    content: str
    token_name: str = TokenName.PARSE_ERROR.value

    def __str__(self) -> str:
        """
        String representation of the parse error.

        Returns:
            str: Empty string as parse errors do not have a string representation.
        """

        return ""
