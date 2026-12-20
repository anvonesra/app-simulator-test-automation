import os
from dotenv import load_dotenv

load_dotenv()

# Базовый URL берётся из .env (переменная BASE_URL)
BASE_URL = os.getenv("BASE_URL")

# Путь к БД — тоже из .env (пригодится для тестов с БД)
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "postgres")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "postgres")

# Эндпоинты
LOGS_ENDPOINT = "/logs"
STATUS_ENDPOINT = "/api/status"
UPDATE_ENABLED_ENDPOINT = "/api/update-enabled"
PHRASE_ENDPOINT = "/api/phrase-of-the-day"

# Ожидаемое сообщение при успешном обновлении статуса
STATUS_SUCCESS_MESSAGE = "Status updated successfully"

# Диапазоны статуса: (значение, ожидаемая строка)
# 0–20 -> BAD, 21–80 -> WARNING, 81–100 -> HEALTHY
STATUS_CASES = [
    # 0–20 -> BAD
    (0,  "BAD"),
    (10, "BAD"),
    (20, "BAD"),
    # 21–80 -> WARNING
    (21, "WARNING"),
    (50, "WARNING"),
    (80, "WARNING"),
    # 81–100 -> HEALTHY
    (81,  "HEALTHY"),
    (90,  "HEALTHY"),
    (100, "HEALTHY"),
]

# Невалидные тела запроса для POST /api/status (ожидается 422)
INVALID_STATUS_PAYLOADS = [
    {},
    {"status": "abc"},
    {"status": None},
    {"status": [1, 2]},
]
