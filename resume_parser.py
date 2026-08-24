import io
import os

from pypdf import PdfReader
import docx2txt


def extract_resume_text(
    uploaded_file
):

    filename = (
        uploaded_file.name
        .lower()
    )

    data = uploaded_file.getvalue()

    # ==========================================
    # PDF
    # ==========================================

    if filename.endswith(".pdf"):

        reader = PdfReader(
            io.BytesIO(data)
        )

        pages = []

        for page in reader.pages:

            text = page.extract_text()

            if text:
                pages.append(text)

        return "\n".join(
            pages
        ).strip()

    # ==========================================
    # DOCX
    # ==========================================

    if filename.endswith(".docx"):

        temp_path = (
            "_temporary_resume.docx"
        )

        with open(
            temp_path,
            "wb"
        ) as file:

            file.write(data)

        try:

            text = docx2txt.process(
                temp_path
            )

            return text.strip()

        finally:

            if os.path.exists(
                temp_path
            ):

                os.remove(
                    temp_path
                )

    # ==========================================
    # TXT
    # ==========================================

    if filename.endswith(".txt"):

        return data.decode(
            "utf-8",
            errors="ignore"
        ).strip()

    raise ValueError(
        "Unsupported file type. "
        "Please upload PDF, DOCX or TXT."
    )