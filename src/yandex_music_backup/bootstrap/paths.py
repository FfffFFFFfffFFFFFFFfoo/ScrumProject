from pathlib import Path

from platformdirs import user_data_dir

APP_DATA_DIR = Path(user_data_dir()) / "yandex-music-backup"

CONFIG_FILE = APP_DATA_DIR / "config.json"
