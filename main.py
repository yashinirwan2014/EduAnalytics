import csv
from pathlib import Path

SUBJECTS = ["Physics", "Chemistry", "Mathematics", "English", "IP"]
SOURCE = Path("data/marks.csv")

def load_records(path=SOURCE):
    records = []
    with open(path, newline="", encoding="utf-8") as file:
        for line, row in enumerate(csv.DictReader(file), 2):
            try:
                marks = {subject: int(row[subject]) for subject in SUBJECTS}
                if any(mark < 0 or mark > 100 for mark in marks.values()):
                    raise ValueError("marks outside 0–100")
                records.append({"name": row["student"].strip(), "marks": marks})
            except (KeyError, ValueError) as error:
                print(f"Skipped row {line}: {error}")
    return records

def student_summary(record):
    total = sum(record["marks"].values())
    return {"student": record["name"], "total": total,
            "percentage": round(total / len(record["marks"]), 2)}

def subject_summary(records):
    result = {}
    for subject in SUBJECTS:
        values = [r["marks"][subject] for r in records]
        result[subject] = {
            "average": round(sum(values) / len(values), 2) if values else 0,
            "highest": max(values) if values else 0,
            "lowest": min(values) if values else 0
        }
    return result

def export_report(records, destination="reports/rank_list.csv"):
    Path(destination).parent.mkdir(parents=True, exist_ok=True)
    ranked = sorted((student_summary(r) for r in records),
                    key=lambda item: (-item["total"], item["student"]))
    with open(destination, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["rank", "student", "total", "percentage"])
        writer.writeheader()
        for rank, item in enumerate(ranked, 1):
            writer.writerow({"rank": rank, **item})

def main():
    try:
        records = load_records()
    except OSError as error:
        print("Could not open data:", error)
        return
    if not records:
        print("No valid student records.")
        return
    ranked = sorted((student_summary(r) for r in records),
                    key=lambda item: (-item["total"], item["student"]))
    print("CLASS REPORT")
    print("Students:", len(records))
    print("Class average:", round(sum(x["percentage"] for x in ranked) / len(ranked), 2))
    for rank, item in enumerate(ranked, 1):
        print(rank, item["student"], item["total"], item["percentage"])
    print("SUBJECT REPORT")
    for subject, values in subject_summary(records).items():
        print(subject, values)
    export_report(records)
    print("Saved reports/rank_list.csv")

if __name__ == "__main__":
    main()