# GeoAI Auto-Response Service Configuration

# API Settings
API_HOST = "0.0.0.0"
API_PORT = 8000
DEBUG = True

# Geo Services
GEO_SERVICES = {
    "nominatim": {
        "url": "https://nominatim.openstreetmap.org",
        "timeout": 10
    },
    "overpass": {
        "url": "https://overpass-api.de/api/interpreter",
        "timeout": 30
    }
}

# Auto-Response Templates
RESPONSE_TEMPLATES = {
    "location_query": "Найдено местоположение: {address}\nКоординаты: {lat}, {lon}",
    "nearby_search": "Найдено {count} объектов рядом:\n{items}",
    "error": "Извините, не удалось обработать запрос. Попробуйте позже."
}

# Logging
LOG_LEVEL = "INFO"
LOG_FILE = "logs/geoai.log"
