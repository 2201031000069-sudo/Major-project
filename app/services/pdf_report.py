from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import io

def build_pdf(repo_data, dashboard):

    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)

    y = 750

    c.drawString(50, y, f"Repo Report: {repo_data['name']}")
    y -= 30
    c.drawString(50, y, f"Score: {repo_data['repo_score']}")
    y -= 20
    c.drawString(50, y, f"Grade: {repo_data['repo_grade']}")

    y -= 40
    c.drawString(50, y, "Breakdown:")

    for k,v in dashboard["breakdown"].items():
        y -= 20
        c.drawString(70, y, f"{k}: {v}")

    y -= 30
    c.drawString(50, y, "Risks:")

    for r in dashboard["risks"]:
        y -= 20
        c.drawString(70, y, r)

    c.save()
    buffer.seek(0)
    return buffer