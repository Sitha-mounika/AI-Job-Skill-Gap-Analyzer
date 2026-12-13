
import fitz


def extract_resume_text(uploaded_pdf):

    """
    Extract text from an uploaded PDF resume.
    """

    # Step 1: Check whether PDF is uploaded

    if uploaded_pdf is None:

        raise ValueError("Please upload a resume PDF.")

    # Step 2: Read PDF file bytes

    pdf_bytes = uploaded_pdf.getvalue()

    if not pdf_bytes:

        raise ValueError("The uploaded PDF is empty.")

    # Step 3: Open the PDF using PyMuPDF

    text_content = []

    try:

        with fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        ) as pdf_document:

            # Step 4: Read each page

            for page in pdf_document:

                page_text = page.get_text()

                text_content.append(page_text)

    except Exception as error:

        raise ValueError(
            f"Unable to read PDF file: {error}"
        )

    # Step 5: Combine all page text

    resume_text = "\n".join(text_content)

    # Step 6: Check extracted text

    if not resume_text.strip():

        raise ValueError(
            "No readable text found. "
            "Your PDF may be scanned or image-based."
        )

    # Step 7: Return extracted resume text

    return resume_text
