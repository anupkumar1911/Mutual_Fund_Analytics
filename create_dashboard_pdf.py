from pathlib import Path
from reportlab.lib.pagesizes import landscape, A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Image,
    PageBreak
)
from reportlab.lib.units import mm

BASE_DIR = Path(__file__).resolve().parent
EXPORT_DIR = BASE_DIR / "reports" / "dashboard_exports"

PDF_PATH = EXPORT_DIR / "mutual_fund_dashboard_report.pdf"

images = [
    ("industry_overview.png", "Industry Overview"),
    ("fund_performance.png", "Fund Performance"),
    ("investor_analytics.png", "Investor Analytics"),
    ("sip_market_trends.png", "SIP & Market Trends")
]

doc = SimpleDocTemplate(
    str(PDF_PATH),
    pagesize=landscape(A4),
    rightMargin=10 * mm,
    leftMargin=10 * mm,
    topMargin=10 * mm,
    bottomMargin=10 * mm
)

page_width, page_height = landscape(A4)

available_width = page_width - 20 * mm
available_height = page_height - 20 * mm

story = []

for index, (filename, title) in enumerate(images):

    image_path = EXPORT_DIR / filename

    if not image_path.exists():
        raise FileNotFoundError(f"Missing image: {image_path}")

    img = Image(str(image_path))

    img_width, img_height = img.imageWidth, img.imageHeight

    scale = min(
        available_width / img_width,
        available_height / img_height
    )

    img.drawWidth = img_width * scale
    img.drawHeight = img_height * scale

    story.append(img)

    if index < len(images) - 1:
        story.append(PageBreak())

doc.build(story)

print("PDF created successfully:")
print(PDF_PATH)
print("Total dashboard pages: 4")