from pathlib import Path
from datetime import datetime

def create_pdf_report(result, output_dir):
    # Android's native PdfDocument API avoids bundling a large PDF library.
    from jnius import autoclass
    PdfDocument = autoclass("android.graphics.pdf.PdfDocument")
    Paint = autoclass("android.graphics.Paint")
    Color = autoclass("android.graphics.Color")
    FileOutputStream = autoclass("java.io.FileOutputStream")
    Environment = autoclass("android.os.Environment")

    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    filename = f"BMI_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    path = out_dir / filename

    pdf = PdfDocument()
    info = PdfDocument.PageInfo.Builder(595, 842, 1).create()
    page = pdf.startPage(info)
    canvas = page.getCanvas()
    paint = Paint()
    paint.setAntiAlias(True)

    paint.setColor(Color.rgb(20, 36, 58))
    paint.setTextSize(25)
    canvas.drawText("BMI Health Report", 48, 72, paint)

    paint.setTextSize(12)
    paint.setColor(Color.rgb(100, 116, 139))
    canvas.drawText(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}", 48, 100, paint)

    lines = [
        f"Age: {result['age']} years",
        f"Gender: {result['gender']}",
        f"Height: {result['height_cm']:.1f} cm",
        f"Weight: {result['weight_kg']:.1f} kg",
        f"BMI: {result['bmi']:.1f}",
        f"Assessment: {result['category']}",
        "",
        "Health information",
        result["recommendation"],
        "",
        "Important: BMI is a screening measure, not a diagnosis.",
        "For people under 18, age- and sex-specific growth charts are required."
    ]
    y = 150
    paint.setColor(Color.rgb(35, 48, 65))
    paint.setTextSize(15)
    for line in lines:
        if len(line) <= 68:
            canvas.drawText(line, 48, y, paint)
            y += 30
        else:
            # Conservative wrapping for the report's fixed page width.
            words, current = line.split(), ""
            for word in words:
                candidate = (current + " " + word).strip()
                if len(candidate) > 68:
                    canvas.drawText(current, 48, y, paint); y += 24
                    current = word
                else:
                    current = candidate
            if current:
                canvas.drawText(current, 48, y, paint); y += 30

    pdf.finishPage(page)
    stream = FileOutputStream(str(path))
    try:
        pdf.writeTo(stream)
    finally:
        stream.close()
        pdf.close()
    return str(path)
