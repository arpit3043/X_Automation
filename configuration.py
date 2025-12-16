from abc import ABC, abstractmethod
from typing import Optional


class ConfigurationLoader(ABC):

    @abstractmethod
    def load(self) -> None:
        pass

    @abstractmethod
    def get(self, key: str, default: Optional[str] = None) -> Optional[str]:
        pass
