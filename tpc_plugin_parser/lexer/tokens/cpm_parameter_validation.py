"""Class to hold the parameter validation token."""

from dataclasses import dataclass

from tpc_plugin_parser.lexer.utilities.token_name import TokenName


@dataclass(frozen=True)
class CPMParameterValidation:
    """Dataclass to hold variable cpm parameter validation details."""

    line_number: int
    name: str
    source: str
    mandatory: str = "no"
    allow_characters: str | None = None
    token_name: str = TokenName.CPM_PARAMETER_VALIDATION.value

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
        String representation of the parameter validation.

        Returns:
            str: String representation of the parameter validation.
        """
        str_rep: str = f"{self.name}, source={self.source}, Mandatory={self.mandatory}"
        if self.allow_characters:
            str_rep += f", allowcharacters={self.allow_characters}"
        return str_rep
