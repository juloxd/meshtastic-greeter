import requests
import json

MESHTASTIC_API_URL = "http://localhost:5000"


def get_messages() -> dict[str, str]:
    try:
        messages_json = requests.get(f'{MESHTASTIC_API_URL}/messages')

        return json.loads(messages_json.text)
    except:
        return {}


print(get_messages())
