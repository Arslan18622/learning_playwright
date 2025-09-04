import os
import configparser
import pathlib
import tomllib

from dotenv import load_dotenv

def get_env(request):
    return request.config.getoption("--env").lower()

def get_base_url(env):
    config = configparser.ConfigParser()
    config.read('pytest.ini')
    env_key = f"{env.lower()}_base_url"
    return config.get('base_urls', env_key)

def get_user_name(env):
    load_dotenv()
    env_prefix = env.upper()
    return os.getenv(f"{env_prefix}_USERNAME")


def get_password(env):
    load_dotenv()
    env_prefix = env.upper()
    return os.getenv(f"{env_prefix}_PASSWORD")