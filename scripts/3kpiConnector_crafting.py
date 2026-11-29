import sys, requests, time, json

import threekpi

url = str(sys.argv[1])
raw = " ".join(sys.argv[2:]).strip()

data = []
for record in raw.split("~"):
    parts = record.split(",")
    if len(parts) < 4:
        continue
    # parts: character, component (may be multi-word), quality, quantity
    character = parts[0].strip()
    quantity = parts[-1].strip()
    quality = parts[-2].strip()
    component = ",".join(parts[1:-2]).strip()
    data.append(json.dumps({
        "character": character,
        "component": component,
        "component_quality": quality,
        "quantity": int(quantity),
    }))

headers = threekpi.headers()

def show(res):
    # The reply first, then one SKIPPED line per name 3kpi doesn't have as a component.
    # apiPostSatchel keeps those names for apiPostComponents
    print(f"{res.status_code} {res.text}")
    try:
        for name in res.json().get("skipped", []):
            print(f"SKIPPED {name}")
    except ValueError:
        pass


try:
    show(requests.post(url, json=data, headers=headers, timeout=30))
except requests.exceptions.SSLError:
    time.sleep(3)
    try:
        show(requests.post(url, json=data, headers=headers, timeout=30))
    except Exception as e:
        print(f"SSL error: {e}")
except Exception as e:
    print(f"Error: {e}")
