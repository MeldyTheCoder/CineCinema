import datetime as dt  # noqa: CPY001
import os
import pathlib

# Корневой каталог проекта
PROJECT_ROOT = pathlib.Path(__file__).parent.parent.parent

# Уникальный ключ проекта для хэширования
PRIVATE_KEY = os.getenv("PRIVATE_KEY", "3roighjerugherokfierhguern3425234")

# Ссылка на подключение к БД
DATABASE_URL = os.getenv("DATABASE_URL", "mysql+asyncmy://root:1234@127.0.0.1:3307/cine?allow_public_key_retrieval=true")

# Ссылка на подключение Redis
REDIS_URL = os.getenv("REDIS_URL", "localhost:6380")

# Режим отладки
DEBUG = bool(os.getenv("DEBUG", "True"))

# Хост сервера
HOST = os.getenv("HOST", "0.0.0.0")  # noqa: S104

# Порт сервера
PORT = int(os.getenv("PORT", "8080"))

# Часовой пояс проекта
TIMEZONE = dt.timezone(offset=dt.timedelta(hours=3))

# Путь, куда будут сохраняться все загруженные файлы
MEDIA_ROOT = PROJECT_ROOT / "src" / "storage"

# Путь, куда будут сохраняться все аватары пользователей
AVATAR_ROOT = MEDIA_ROOT / "avatars"

# Процент зачисляемого бонуса от стоимости заказа
BONUS_LOG_PRICE_PERCENT = 5
