from datetime import datetime, timezone
import json


def fire_alert(id: str):
    payload = {
        "ALERT": f"DEVICE {id} IS DOWN!",
        "TIME": datetime.now(timezone.utc).isoformat(),
    }

    print(json.dumps(payload))
