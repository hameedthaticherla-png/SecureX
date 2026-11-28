from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import csv
from datetime import datetime

training_data = [
    ("Repeated failed SSH login attempts", "suspicious"),
    ("Possible SSH brute force detected", "suspicious"),
    ("Multiple authentication failures", "suspicious"),
    ("Nmap network scan detected", "suspicious"),
    ("Unexpected file creation", "suspicious"),
    ("Malware test signature detected", "suspicious"),
    ("Privilege escalation attempt", "suspicious"),
    ("Successful authorized user login", "benign"),
    ("Routine system update completed", "benign"),
    ("Normal service started successfully", "benign"),
    ("Scheduled backup completed", "benign"),
    ("Regular system information message", "benign"),
    ("Five failed SSH login attempts from one IP", "suspicious"),
    ("Repeated invalid user authentication over SSH", "suspicious"),
    ("Unauthorized login attempt detected", "suspicious"),
    ("Nmap scan detected against the Ubuntu server", "suspicious"),
    ("Network service discovery scan from external host", "suspicious"),
    ("Unexpected modification of a protected system file", "suspicious"),
    ("File integrity monitoring detected suspicious file changes", "suspicious"),
    ("EICAR test signature file detected", "suspicious"),
    ("Possible malware indicator found in a file hash", "suspicious"),
    ("Privilege escalation attempt detected", "suspicious"),
    ("Multiple authentication failures from the same source", "suspicious"),
    ("Suspicious process execution detected", "suspicious"),
    ("SSH login successful for authorized user", "benign"),
    ("System package update completed successfully", "benign"),
    ("Routine scheduled backup completed", "benign"),
    ("Normal system service started", "benign"),
    ("Regular system monitoring information", "benign"),
    ("User logged out successfully", "benign"),
    ("No security issues found during routine check", "benign"),
    ("Normal network connection established", "benign"),
]

texts, labels = zip(*training_data)

model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
    ("classifier", LogisticRegression(max_iter=1000))
])
model.fit(texts, labels)

print("\n===== SECUREX BATCH ALERT ANALYSIS =====")
print("Enter alert descriptions one per line.")
print("Press Enter on an empty line to finish.\n")

alerts = []

while True:
    alert = input("Alert: ").strip()
    if not alert:
        break
    alerts.append(alert)

results = []

for alert in alerts:
    prediction = model.predict([alert])[0]
    confidence = max(model.predict_proba([alert])[0]) * 100

    results.append([datetime.now().isoformat(timespec="seconds"),
                    alert, prediction.upper(), f"{confidence:.2f}%"])

    print(f"\nClassification: {prediction.upper()}")
    print(f"Model confidence: {confidence:.2f}%")

if results:
    with open("analysis_results.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Timestamp", "Alert", "Classification", "Confidence"])
        writer.writerows(results)

    print(f"\n{len(results)} alerts analyzed.")
    print("Results saved to analysis_results.csv")
else:
      print("\nNo alerts entered.")
