
import pymupdf
from docx import Document
from pathlib import Path


def extract_text(file_path):
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError("Resume file not found.")

    if file_path.suffix.lower() == ".pdf":
        with pymupdf.open(file_path) as pdf:
            return "\n".join(page.get_text() for page in pdf).strip()

    elif file_path.suffix.lower() == ".docx":
        document = Document(file_path)
        return "\n".join(p.text for p in document.paragraphs).strip()

    else:
        raise ValueError("Only PDF and DOCX files are supported.")


if __name__ == "__main__":
    path = input("Enter resume file path: ").strip().strip('"')

    try:
        text = extract_text(path)
        print("\n--- Extracted Resume Text ---\n")
        print(text if text else "No text found in the resume.")

    except (FileNotFoundError, ValueError) as error:
        print("Error:", error)
