"""
Reads text out of an uploaded file so you don't have to.

Handles .pdf and .txt. You don't need to understand what's in here,
you just need to use it:

    from doc_helper import read_file
    text = read_file(uploaded_file)

Needs:  pip install pypdf
"""


from pypdf import PdfReader


def read_file(uploaded_file) -> str:
    """
    Extracts text from PDF, TXT and Markdown files.
    """

    name = uploaded_file.name.lower()

    if name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)

        pages = [
            page.extract_text() or ""
            for page in reader.pages
        ]

        text = "\n".join(pages)

    elif name.endswith((".txt", ".md")):
        content = uploaded_file.read()
        text = content.decode("utf-8", errors="ignore")

    else:
        raise ValueError(
            f"Unsupported file format: {name}"
        )

    text = text.strip()

    if not text:
        raise ValueError(
            f"No readable text found in {name}. "
            "The PDF may be scanned or empty."
        )

    return text
