import requests
import time

WEBHOOK_URL = "COLE_SEU_WEBHOOK_AQUI"

ultimo_tweet = None

while True:
    try:
        url = "https://nitter.net/OWCavalry"

        html = requests.get(url).text

        if "/OWCavalry/status/" in html:
            inicio = html.find("/OWCavalry/status/")
            fim = html.find('"', inicio)

            tweet = html[inicio:fim]

            if tweet != ultimo_tweet:
                ultimo_tweet = tweet

                requests.post(
                    WEBHOOK_URL,
                    json={
                        "content":
                        f"🚨 Novo post do OWCavalry!\nhttps://x.com{tweet}"
                    }
                )

        time.sleep(300)

    except Exception:
        time.sleep(300)
