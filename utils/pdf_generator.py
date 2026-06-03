from fpdf import FPDF

def create_pdf(report_text):

    # Replace problematic Unicode characters
    report_text = (
        report_text
        .replace("—", "-")
        .replace("–", "-")
        .replace("•", "*")
        .replace("₹", "Rs.")
        .replace("“", '"')
        .replace("”", '"')
        .replace("'", "'")
        .replace("'", "'")
        .replace("📈", "")
        .replace("📊", "")
        .replace("🎯", "")
        .replace("⚠️", "")
        .replace("⚔️", "")
        .replace("💰", "")
    )

    pdf = FPDF()

    pdf.set_auto_page_break(
        auto=True,
        margin=15
    )

    pdf.add_page()

    pdf.set_font(
        "Arial",
        size=12
    )

    for line in report_text.split("\n"):

        try:

            pdf.multi_cell(
                0,
                8,
                txt=line.encode(
                    "latin-1",
                    "replace"
                ).decode(
                    "latin-1"
                )
            )

        except Exception:
            pass

    file_path = "marketmind_report.pdf"

    pdf.output(file_path)

    return file_path