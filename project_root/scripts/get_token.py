from dotenv import load_dotenv, set_key
from src.utils.token_manager import UiTokenManager
from pathlib import Path

ENV_PATH = Path(".env")

def main():
    load_dotenv()

    manager = UiTokenManager()
    token = manager.login_and_get_token()

    set_key(ENV_PATH, "ECI_ACCESS_TOKEN", token)

if __name__ == "__main__":
    main()
