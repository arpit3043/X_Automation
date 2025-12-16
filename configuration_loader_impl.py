import os
from dotenv import load_dotenv
from typing import Optional

from config.configuration import ConfigurationLoader


class EnvConfigurationLoader(ConfigurationLoader):

    def __init__(self, env_file: str = ".env"):
        self._env_file = env_file
        self._loaded = False

    def load(self) -> None:
        if not self._loaded:
            load_dotenv(self._env_file)
            self._loaded = True

    def get(self, key: str, default: Optional[str] = None) -> Optional[str]:
        if not self._loaded:
            raise RuntimeError("Configuration not loaded. Call load() first.")
        return os.getenv(key, default)
