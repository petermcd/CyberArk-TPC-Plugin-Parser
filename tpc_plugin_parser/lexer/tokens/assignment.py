"""Class to hold the assignment token."""

from dataclasses import dataclass

from tpc_plugin_parser.lexer.utilities.token_name import TokenName


@dataclass(frozen=True)
class Assignment:
    """Dataclass to hold variable assignment details."""

    line_number: int
    name: str
    equals: str | None = None
    assigned: str | None = None
    token_name: str = TokenName.ASSIGNMENT.value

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
        String representation of the assignment.

        Returns:
            str: String representation of the assignment.
        """
        str_rep: str = f"{self.name}"
        if self.equals is not None:
            str_rep += f"{self.equals}"
        if self.assigned is not None:
            str_rep += f"{self.assigned}"
        return str_rep
