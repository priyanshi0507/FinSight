# FinSight

FinSight is an AI-powered financial intelligence tool
designed to analyse company annual reports and answer
financial questions using document-grounded information.

## Current Features

- PDF text extraction using PyMuPDF
- Page-wise text extraction
- Page number preservation
- Basic PDF validation
- JSON-based structured data storage

## Tech Stack

- Python
- PyMuPDF
- JSON

## Project Structure

FinSight/
├── data/
│ └── reports/
├── src/
│ └── pdf_extractor.py
├── outputs/
├── requirements.txt
└── README.md

## How to Run

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

4. Place your PDF inside data/reports/.
5. Run:

   python src/pdf_extractor.py

## Current Status

Day 01: PDF extraction pipeline completed.
