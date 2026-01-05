import json
import pandas as pd

clean_rows = []

with open("WEB_APPLICATION_PAYLOADS.jsonl", "r", encoding="utf-8", errors="ignore") as f:
    content = f.read()

# Remove starting/ending brackets safely
content = content.strip()
if content.startswith("["):
    content = content[1:]
if content.endswith("]"):
    content = content[:-1]

# Split objects
objects = content.split("},")

for i, obj in enumerate(objects, start=1):
    obj = obj.strip()

    if not obj.endswith("}"):
        obj = obj + "}"

    try:
        data = json.loads(obj)
        clean_rows.append(data)
    except json.JSONDecodeError:
        print(f"⚠️ Skipping broken object {i}")

df = pd.DataFrame(clean_rows)

print("Columns:", df.columns)
print("Total valid records:", len(df))

df.to_csv("web_attack_dataset.csv", index=False)
print("✅ CSV created successfully")
