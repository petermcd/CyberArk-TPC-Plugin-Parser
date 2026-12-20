"""Class to hold the section header token."""

from dataclasses import dataclass

from tpc_plugin_parser.lexer.utilities.token_name import TokenName


@dataclass(frozen=True)
class SectionHeader:
    """Dataclass to hold a section header name."""

    line_number: int
    name: str
    token_name: str = TokenName.SECTION_HEADER.value

    @property
    def name_normalised(self) -> str:
        """
        Normalised version of the name.

        Returns:
            str: Normalised name.
        """
        return self.name.lower()

    def __str__(self) -> str:
        """
        String representation of the section header.

        Returns:
            str: String representation of the section header.
        """
        return f"[{self.name}]"
