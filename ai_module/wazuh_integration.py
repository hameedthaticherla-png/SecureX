import csv
import subprocess
import sys
import re

classifier = "alert_classifier.py"

with open("Wazuh.csv", newline="") as f:
    alerts = list(csv.DictReader(f))

results = []

for alert in alerts:
    description = alert.get("rule.description", "")
    process = subprocess.run(
        [sys.executable, classifier],
        input=description + "\n\n",
        capture_output=True,
        text=True
    )

    output = process.stdout + process.stderr
    category = re.search(r"\b(suspicious|benign)\b", output, re.I)
    confidence = re.search(r"(\d+(?:\.\d+)?)\s*%", output)

    results.append({
        **alert,
        "ml_prediction": category.group(1).lower() if category else "unparsed",
        "confidence": confidence.group(1) + "%" if confidence else "unavailable",
        "classifier_output": output.strip()
    })

with open("analysis_results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print("Processed:", len(results))
for result in results:
    print(result["ml_prediction"], result["confidence"])
print("Saved: analysis_results.csv")
