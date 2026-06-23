import sys
import subprocess

# Install python-docx if it's not already installed
try:
    from docx import Document
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "python-docx"])
    from docx import Document

document = Document()

# Add Title
document.add_heading('Task 3 — Core Architecture Report', 0)

# Add Student Info
document.add_paragraph('Name: Chesta')
document.add_paragraph('Email: cheshtawadhwa706@gamil.com')

# Add Summary
document.add_heading('Summary of Work', level=1)
document.add_paragraph(
    'A modular, config-driven machine learning pipeline was successfully implemented. '
    'The project structure enforces strict separation of concerns among data ingestion, '
    'feature engineering, model definition, and evaluation.'
)

document.add_heading('Deliverables', level=2)
document.add_paragraph('1. Modular Project Structure: Clean separation of data, features, model, and evaluation modules.')
document.add_paragraph('2. Config-Driven Pipeline: Parameters and paths are controlled via config.yaml, preventing hardcoded values.')
document.add_paragraph('3. Reproducible Train/Eval Skeleton: A single harness.py script that runs the full pipeline with a fixed seed.')

document.add_heading('Verification Results', level=2)
document.add_paragraph(
    'The baseline model (Logistic Regression) was trained and evaluated on a synthetic '
    'dataset using the implemented harness. The metrics output successfully, confirming that the architecture allows for easy model swapping and transparent evaluation.'
)

document.save('report.docx')
print("Report generated successfully as report.docx")
