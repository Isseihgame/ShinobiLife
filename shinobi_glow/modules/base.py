"""Base module interface for all Shinobi Glow domains."""

from abc import ABC, abstractmethod


class BaseModule(ABC):
    """Every domain module follows the same contract."""

    @abstractmethod
    def respond(self, question: str, profile: dict) -> str:
        """Answer a question within this domain."""

    @abstractmethod
    def daily(self, profile: dict) -> list[str]:
        """Return today's protocol steps."""

    @abstractmethod
    def weekly_check(self, profile: dict) -> list[str]:
        """Return weekly audit items."""
