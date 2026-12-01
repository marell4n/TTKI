import os
import re
import shutil
import subprocess
import pypdf
from docx import Document
from docx.shared import Pt, Inches

OUT_DIR = r"c:\ttki\final_submission"
PANDOC = r"C:\Users\Vemas Satria\AppData\Local\Pandoc\pandoc.exe"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

os.makedirs(OUT_DIR, exist_ok=True)


def md_to_html_body(md_path: str) -> str:
    res = subprocess.run(
        [PANDOC, md_path, "-f", "gfm", "-t", "html5", "--mathml"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return res.stdout


def build_html(title: str, body_html: str, css: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>{title}</title>
<style>
{css}
</style>
</head>
<body>
{body_html}
</body>
</html>"""


def html_to_pdf(html_path: str, pdf_path: str):
    abs_html = "file:///" + os.path.abspath(html_path).replace("\\", "/")
    subprocess.run(
        [
            EDGE,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            f"--print-to-pdf={os.path.abspath(pdf_path)}",
            "--no-pdf-header-footer",
            abs_html,
        ],
        check=True,
        capture_output=True,
    )


def md_to_docx(md_path: str, docx_path: str):
    subprocess.run(
        [PANDOC, md_path, "-f", "gfm", "-t", "docx", "-o", docx_path],
        check=True,
        capture_output=True,
    )


def inline_images_as_file_urls(md_text: str) -> str:
    # Ensure compact figures are referenced in IMRAD markdown for local PDF/DOCX rendering
    md_text = md_text.replace(
        "file:///c:/ttki/figures/fig0_chronological_split_flowchart.png",
        "c:/ttki/figures/fig0_compact.png",
    )
    md_text = md_text.replace(
        "file:///c:/ttki/figures/fig1_eda_distribution.png",
        "c:/ttki/figures/fig1_compact.png",
    )
    md_text = md_text.replace(
        "file:///c:/ttki/figures/fig3_calibration_comparison.png",
        "c:/ttki/figures/fig3_compact.png",
    )
    return md_text


def main():
    # 1. Copy Matriks CSV & XLSX
    shutil.copy2(r"c:\ttki\docs\MATRIKS_LITERATUR.csv", os.path.join(OUT_DIR, "01b_Matriks_Sintesis_Literatur.csv"))
    shutil.copy2(r"c:\ttki\docs\MATRIKS_LITERATUR.xlsx", os.path.join(OUT_DIR, "01b_Matriks_Sintesis_Literatur.xlsx"))

    # 2. Proposal & Matriks PDF + DOCX
    prop_md = r"c:\ttki\docs\PROPOSAL_FULL_WITH_MATRIX.md"
    prop_body = md_to_html_body(prop_md)
    prop_css = """
    @page { size: A4; margin: 1.8cm 1.8cm; }
    body { font-family: 'Times New Roman', Times, serif; font-size: 9.5pt; line-height: 1.35; color: #111; }
    h1 { font-size: 13pt; color: #1a365d; border-bottom: 1.5px solid #1a365d; padding-bottom: 4px; margin-top: 12px; }
    table { width: 100%; border-collapse: collapse; margin: 10px 0; font-size: 8.5pt; }
    th, td { border: 1px solid #cbd5e1; padding: 5px 6px; vertical-align: top; text-align: left; }
    th { background-color: #1e3a5f; color: #fff; font-weight: bold; }
    tr:nth-child(even) td { background-color: #f8fafc; }
    """
    prop_html = os.path.join(OUT_DIR, "_tmp_prop.html")
    open(prop_html, "w", encoding="utf-8").write(build_html("Proposal & Matriks Sintesis - TTKI P5", prop_body, prop_css))
    html_to_pdf(prop_html, os.path.join(OUT_DIR, "01_Proposal_dan_Matriks_Literatur_P5.pdf"))
    md_to_docx(prop_md, os.path.join(OUT_DIR, "01_Proposal_dan_Matriks_Literatur_P5.docx"))

    # 3. IMRAD Paper PDF (target: strictly 6-8 pages) + DOCX
    raw_imrad = open(r"c:\ttki\paper\paper_imrad.md", encoding="utf-8").read()
    imrad_render_md = os.path.join(OUT_DIR, "_tmp_imrad.md")
    cleaned_imrad = inline_images_as_file_urls(raw_imrad)
    # Format equations cleanly without $$ overflow for Pandoc -> HTML mathml / plain crisp display
    cleaned_imrad = cleaned_imrad.replace(
        "$$\\text{Persamaan (1): } P(y = 1 \\mid f) = \\frac{1}{1 + \\exp(A \\cdot f + B)}$$",
        "**Persamaan (1):** `P(y = 1 | f) = 1 / [1 + exp(A · f + B)]`",
    )
    cleaned_imrad = cleaned_imrad.replace(
        "$$\\text{Persamaan (2): } \\text{ECE} = \\sum_{b=1}^{B} \\frac{N_b}{N} |\\text{acc}(b) - \\text{conf}(b)|$$",
        "**Persamaan (2):** `ECE = Σ (N_b / N) · |acc(b) − conf(b)|`  *(b = 1..10)*",
    )
    cleaned_imrad = cleaned_imrad.replace(
        "$$\\text{Persamaan (3): } \\text{Recall}_{\\max} = \\frac{1.657}{2.936} \\approx 56,44\\%$$",
        "**Persamaan (3):** `Recall_max = 1.657 / 2.936 ≈ 56,44%`",
    )
    # Replace inline simple latex tokens so no ugly raw $ remains
    cleaned_imrad = (
        cleaned_imrad.replace("$\\rightarrow$", "→")
        .replace("$n\\_estimators=200$", "`n_estimators=200`")
        .replace("$max\\_depth=12$", "`max_depth=12`")
        .replace("$min\\_samples\\_leaf=5$", "`min_samples_leaf=5`")
        .replace("$k = 1.657$", "*k* = 1.657")
        .replace("$10\\% \\times 16.579$", "10% × 16.579")
        .replace("$N=16.579$", "*N* = 16.579")
        .replace("$10^{-9}$", "10⁻⁹")
        .replace("$\\text{Precision@10\\%}$", "**Precision@10%**")
        .replace("$\\text{Recall@10\\%}$", "**Recall@10%**")
        .replace("$\\text{Lift}$", "**Lift**")
        .replace("$\\text{PR-AUC}$", "**PR-AUC**")
    )
    open(imrad_render_md, "w", encoding="utf-8").write(cleaned_imrad)

    imrad_body = md_to_html_body(imrad_render_md)
    # Fix local image paths for Edge HTML
    imrad_body = imrad_body.replace('src="c:/ttki/figures/', 'src="file:///c:/ttki/figures/')

    # Tune CSS to fit cleanly in 7 full balanced pages (center of TTKI 6-8 page requirement)
    imrad_css = """
    @page { size: A4; margin: 2.0cm 2.1cm; }
    body { font-family: 'Times New Roman', Times, serif; font-size: 10pt; line-height: 1.38; color: #111; text-align: justify; }
    h1 { font-size: 13.5pt; line-height: 1.22; text-align: center; color: #0f172a; margin: 0 0 6px 0; }
    h1 + p { text-align: center; margin: 2px 0 10px 0; font-size: 9.2pt; }
    h2 { font-size: 11.5pt; color: #1e3a5f; margin: 12px 0 5px 0; border-bottom: 1px solid #cbd5e1; padding-bottom: 2px; page-break-after: avoid; }
    h3 { font-size: 10.5pt; color: #1e293b; margin: 9px 0 4px 0; page-break-after: avoid; }
    p { margin: 0 0 6px 0; }
    ul, ol { margin: 3px 0 7px 0; padding-left: 19px; }
    li { margin-bottom: 3px; }
    blockquote { border-left: 3px solid #1e3a5f; margin: 6px 0; padding: 4px 10px; background: #f8fafc; font-size: 9.6pt; }
    code { font-family: Consolas, monospace; font-size: 8.6pt; background: #f1f5f9; padding: 1px 3px; border-radius: 2px; }
    img { display: block; max-width: 96%; max-height: 220px; margin: 6px auto 2px auto; page-break-after: avoid; }
    p:has(strong:first-child:only-child) { page-break-after: avoid; }
    table { width: 100%; border-collapse: collapse; margin: 5px 0 8px 0; font-size: 8.5pt; page-break-inside: avoid; }
    th, td { border: 1px solid #94a3b8; padding: 3.5px 5px; text-align: center; }
    th:first-child, td:first-child { text-align: left; }
    th { background-color: #1e3a5f; color: #fff; font-weight: bold; }
    tr:nth-child(even) td { background-color: #f8fafc; }
    hr { border: none; border-top: 1px solid #e2e8f0; margin: 8px 0; }
    """
    imrad_html = os.path.join(OUT_DIR, "_tmp_imrad.html")
    imrad_pdf = os.path.join(OUT_DIR, "02_Artikel_Ilmiah_IMRAD_P5.pdf")
    open(imrad_html, "w", encoding="utf-8").write(build_html("Artikel Ilmiah IMRAD - TTKI P5", imrad_body, imrad_css))
    html_to_pdf(imrad_html, imrad_pdf)
    md_to_docx(imrad_render_md, os.path.join(OUT_DIR, "02_Artikel_Ilmiah_IMRAD_P5.docx"))

    # Copy verified IMRAD PDF to paper/ & root
    shutil.copy2(imrad_pdf, r"c:\ttki\paper\paper_imrad_final_8pages.pdf")
    shutil.copy2(imrad_pdf, r"c:\ttki\paper_final.pdf")

    # 4. Minggu 5 Peer Review & Response PDF + DOCX
    m5_md = r"c:\ttki\paper\minggu5_peer_review_dan_respon.md"
    m5_text = open(m5_md, encoding="utf-8").read()
    m5_clean_md = os.path.join(OUT_DIR, "_tmp_m5.md")
    m5_text = (
        m5_text.replace("$N_b$", "*N_b*")
        .replace("$\\text{acc}(b)$", "acc(*b*)")
        .replace("$\\text{conf}(b)$", "conf(*b*)")
        .replace("$k$", "*k*")
        .replace("$k=1.657$", "*k* = 1.657")
        .replace("$N=16.579$", "*N* = 16.579")
        .replace("$10^{-9}$", "10⁻⁹")
        .replace("$1.657 / 2.936 \\approx 56,44\\%$", "1.657 / 2.936 ≈ 56,44%")
        .replace("$\\text{ECE} = \\sum_{b=1}^{B} \\frac{N_b}{N} |\\text{acc}(b) - \\text{conf}(b)|$", "ECE = Σ (N_b / N) · |acc(b) − conf(b)|")
        .replace("$\\text{Recall}_{\\max} = 1.657/2.936 \\approx 56,44\\%$", "Recall_max = 1.657 / 2.936 ≈ 56,44%")
    )
    open(m5_clean_md, "w", encoding="utf-8").write(m5_text)

    m5_body = md_to_html_body(m5_clean_md)
    m5_css = """
    @page { size: A4; margin: 1.8cm 1.8cm; }
    body { font-family: 'Times New Roman', Times, serif; font-size: 9.5pt; line-height: 1.35; color: #111; }
    h1 { font-size: 13pt; color: #1a365d; border-bottom: 1.5px solid #1a365d; padding-bottom: 4px; }
    h2 { font-size: 11pt; color: #1e3a5f; margin-top: 12px; border-bottom: 1px solid #cbd5e1; padding-bottom: 2px; }
    h3 { font-size: 10pt; color: #1e293b; margin-top: 8px; }
    table { width: 100%; border-collapse: collapse; margin: 8px 0; font-size: 8.5pt; }
    th, td { border: 1px solid #cbd5e1; padding: 5px 6px; vertical-align: top; text-align: left; }
    th { background-color: #1e3a5f; color: #fff; font-weight: bold; }
    tr:nth-child(even) td { background-color: #f8fafc; }
    blockquote { border-left: 3px solid #1e3a5f; margin: 5px 0; padding: 3px 10px; background: #f8fafc; font-size: 9pt; }
    """
    m5_html = os.path.join(OUT_DIR, "_tmp_m5.html")
    open(m5_html, "w", encoding="utf-8").write(build_html("Peer Review & Respon Minggu 5 - TTKI P5", m5_body, m5_css))
    html_to_pdf(m5_html, os.path.join(OUT_DIR, "03_Peer_Review_dan_Respon_Minggu5_P5.pdf"))
    md_to_docx(m5_clean_md, os.path.join(OUT_DIR, "03_Peer_Review_dan_Respon_Minggu5_P5.docx"))

    # Clean up temporary build files
    for tmp in os.listdir(OUT_DIR):
        if tmp.startswith("_tmp_"):
            os.remove(os.path.join(OUT_DIR, tmp))

    # Print page counts of all generated PDFs
    for fn in sorted(os.listdir(OUT_DIR)):
        if fn.endswith(".pdf"):
            r = pypdf.PdfReader(os.path.join(OUT_DIR, fn))
            print(f"{fn}: {len(r.pages)} pages ({os.path.getsize(os.path.join(OUT_DIR, fn))//1024} KB)")


if __name__ == "__main__":
    main()
