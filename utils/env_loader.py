import os
import configparser
from dataclasses import dataclass

from _pytest.config import Config
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Config:
    env: str
    base_url: str
    username: str
    password: str

def load_config(request) -> Config:

    env = request.config.getoption("--env").lower()

    config = configparser.ConfigParser()
    config.read('pytest.ini')
    env_key = f"{env.lower()}_base_url"
    base_url = config.get('base_urls', env_key)

    env_prefix = env.upper()
    username = os.getenv(f"{env_prefix}_USERNAME")
    password = os.getenv(f"{env_prefix}_PASSWORD")

    return Config(env=env, base_url=base_url, username=username, password=password)
