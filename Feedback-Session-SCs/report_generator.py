from fpdf import FPDF

def sanitize_text(text):
    """Convert text to latin-1-safe version by removing unsupported Unicode characters."""
    return text.encode("latin-1", "ignore").decode("latin-1")

def generate_pdf_report(coach_name, responses, path="report.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(0, 10, f"1:1 Interview Report - {sanitize_text(coach_name)}", ln=True)
    pdf.cell(0, 10, "", ln=True)  # blank line

    for idx, response in enumerate(responses, 1):
        question = response["question"]
        answer = response["answer"]

        if question == "Summary":
            pdf.set_font("Arial", style='B', size=12)
            pdf.cell(0, 10, "Summary", ln=True)
            pdf.set_font("Arial", style='', size=12)
            pdf.multi_cell(0, 10, sanitize_text(answer))
            continue

        pdf.set_font("Arial", style='B', size=12)
        pdf.cell(0, 10, f"Q{idx}: {sanitize_text(question)}", ln=True)

        pdf.set_font("Arial", style='', size=12)
        pdf.multi_cell(0, 10, sanitize_text(answer))
        pdf.cell(0, 10, "", ln=True)

    pdf.output(path)
    return path
