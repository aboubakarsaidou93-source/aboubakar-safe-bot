import os
import json
import time
import urllib.request

TOKEN = os.environ.get("TELEGRAM_TOKEN")

if not TOKEN:
    raise RuntimeError("Le token Telegram est manquant.")

API = f"https://api.telegram.org/bot{TOKEN}/"

def send_message(chat_id, text):
    data = json.dumps({
        "chat_id": chat_id,
        "text": text
    }).encode()

    request = urllib.request.Request(
        API + "sendMessage",
        data=data,
        headers={"Content-Type": "application/json"}
    )

    urllib.request.urlopen(request, timeout=30)

def main():
    offset = None
    print("ABOUBAKAR SAFE BOT démarré.")

    while True:
        try:
            url = API + "getUpdates?timeout=25"
            if offset is not None:
                url += f"&offset={offset}"

            with urllib.request.urlopen(url, timeout=35) as response:
                updates = json.loads(response.read())

            for update in updates.get("result", []):
                offset = update["update_id"] + 1
                message = update.get("message", {})
                chat = message.get("chat", {})
                chat_id = chat.get("id")
                text = message.get("text", "")

                if not chat_id:
                    continue

                if text == "/start":
                    send_message(
                        chat_id,
                        "⚽ Bienvenue sur ABOUBAKAR SAFE BOT !\n\n"
                        "Ton assistant d'analyse statistique du football.\n\n"
                        "Commandes :\n"
                        "/analyse - Analyse football\n"
                        "/help - Aide"
                    )

                elif text == "/help":
                    send_message(
                        chat_id,
                        "Utilise /analyse pour commencer."
                    )

                elif text == "/analyse":
                    send_message(
                        chat_id,
                        "📊 Le module d'analyse football sera bientôt disponible."
                    )

                else:
                    send_message(
                        chat_id,
                        "Commande inconnue. Écris /help."
                    )

        except Exception as error:
            print("Erreur :", error)
            time.sleep(5)

if __name__ == "__main__":
    main()
