"""Builds report/FinalProject_written_parts.pdf from the markdown parts (cover, appendix, report, memo, record, Struggle).
Needs pandoc and Google Chrome. Run: python report/build_pdf.py"""
import subprocess, pathlib
from pypdf import PdfWriter
R = pathlib.Path(__file__).resolve().parent
parts = ["00_cover.md", "01_appendix.md", "02_analysis_report.md", "03_board_memo.md", "04_decision_record.md", "07_closing_audit_AI_DRAFT.md", "06_struggle_PLACEHOLDER.md"]
out = R / "build"; out.mkdir(exist_ok=True)
pdfs = []
for p in parts:
    html = out / (p[:-3] + ".html"); pdf = out / (p[:-3] + ".pdf")
    subprocess.run(["pandoc", str(R / p), "-s", "--embed-resources", "--resource-path", str(R), "-c", str(R / "print.css"),
                    "--metadata", "title=" + p[3:-3], "-o", str(html)], check=True, cwd=R)
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf}", html.as_uri()], check=True, capture_output=True)
    pdfs.append(pdf)
w = PdfWriter()
sheet = R / "build_sheet.pdf"
if sheet.exists(): w.append(str(sheet))
for f in pdfs: w.append(str(f))
w.write(str(R / "FinalProject_written_parts.pdf"))
print("pages:", len(w.pages))
