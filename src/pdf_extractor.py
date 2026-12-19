
import pymupdf
import json
from pathlib import Path


def extract_text_from_pdf(pdf_path):

    pdf_path = Path(pdf_path)

    # Check whether the PDF exists
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    pages = []

    # Open the PDF
    with pymupdf.open(pdf_path) as document:

        if len(document) == 0:
            raise ValueError("The PDF contains no pages.")

        # Extract text from every page
        for page_number, page in enumerate(document, start=1):

            text = page.get_text()

            pages.append({
                "page_number": page_number,
                "text": text.strip()
            })

    return pages


if __name__ == "__main__":

    pdf_path = "data/reports/infosys_annual_report.pdf"

    pages = extract_text_from_pdf(pdf_path)

    # Count pages with extractable text
    non_empty_pages = sum(
        1 for page in pages if page["text"]
    )

    print("Total pages:", len(pages))
    print("Pages with text:", non_empty_pages)
    print("Empty pages:", len(pages) - non_empty_pages)

    # Save extracted data as JSON
    output_path = Path("outputs/infosys_extracted.json")

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(pages, file, ensure_ascii=False, indent=4)

    print("Extraction saved successfully!")

    print("\nFirst page preview:")
    print(pages[0]["text"][:1000])
