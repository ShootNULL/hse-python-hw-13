import os
import requests
import json

# Получаем API-ключ из переменной окружения
API_KEY = os.getenv("VT_API_KEY")

if not API_KEY:
    print("Ошибка: API-ключ не найден. Установите переменную окружения VT_API_KEY.")
    exit()

# Пример hash файла
FILE_HASH = "44d88612fea8a8f36de82e1278abb02f"

# URL API VirusTotal (получение информации о файле)
url = f"https://www.virustotal.com/api/v3/files/{FILE_HASH}"

# Заголовки запроса (авторизация по API-ключу)
headers = {
    "x-apikey": API_KEY
}

try:
    response = requests.get(url, headers=headers)

    # Проверка успешности запроса
    if response.status_code == 200:
        data = response.json()

        print("Запрос выполнен успешно.\n")
        print("JSON-ответ от API:\n")

        # Красивый вывод JSON
        print(json.dumps(data, indent=4, ensure_ascii=False))

        # Дополнительно выводим краткий статус анализа
        stats = data["data"]["attributes"]["last_analysis_stats"]
        print("\nКраткая статистика анализа:")
        print(stats)

    else:
        print(f"Ошибка запроса: {response.status_code}")
        print(response.text)

except requests.exceptions.RequestException as e:
    print("Ошибка при выполнении запроса:", e)
