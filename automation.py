import os
import time
import requests

INPUT_FOLDER = "incoming"
OUTPUT_FOLDER = "summaries"

seen = set()

print("Automation started...")

while True:

    files = os.listdir(INPUT_FOLDER)

    for file in files:

        if file.endswith(".txt") and file not in seen:

            print(f"Processing {file}")

            with open(
                os.path.join(INPUT_FOLDER, file),
                "r",
                encoding="utf-8"
            ) as f:
                content = f.read()

            response = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "qwen3:8b",
                    "prompt": f"Summarize this:\n\n{content}",
                    "stream": False
                }
            )

            summary = response.json()["response"]

            output_path = os.path.join(
                OUTPUT_FOLDER,
                file.replace(".txt", "_summary.txt")
            )

            with open(
                output_path,
                "w",
                encoding="utf-8"
            ) as f:
                f.write(summary)

            print(f"Saved summary for {file}")

            seen.add(file)

    time.sleep(3)