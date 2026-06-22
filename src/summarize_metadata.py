import pandas as pd
from pathlib import Path

DATA_FILE = Path("data/image_metadata.csv")
OUTPUT_FILE = Path("outputs/summary_report.txt")

df = pd.read_csv(DATA_FILE)

total_images = len(df)

average_age = df["patient_age"].mean()

modality_counts = df["modality"].value_counts()

images_with_reports = (df["has_report"] == "Yes").sum()

images_without_reports = (df["has_report"] == "No").sum()

OUTPUT_FILE.parent.mkdir(exist_ok=True)

with open(OUTPUT_FILE, "w") as report:

    report.write("Medical Image Metadata Summary\n")
    report.write("=" * 35 + "\n\n")

    report.write(f"Total images: {total_images}\n")
    report.write(f"Average patient age: {average_age:.1f}\n")
    report.write(f"Images with reports: {images_with_reports}\n")
    report.write(f"Images without reports: {images_without_reports}\n\n")

    report.write("Modality Counts:\n")

    for modality, count in modality_counts.items():
        report.write(f"{modality}: {count}\n")

print(f"Summary report created at: {OUTPUT_FILE}")