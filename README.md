# BMI Calculator Android

A standalone, English-only Android BMI calculator built with Python, Kivy and Buildozer.

## Features
- Metric BMI calculation (kg / m²)
- Age and gender fields
- Adult BMI categories
- Age-specific assessment notice for users under 18
- Offline SQLite measurement history
- PDF report generated with Android's native `PdfDocument`
- No network permission or account required

## Build locally
Use Python 3.12 and Java 17 in a supported Linux environment:

```bash
python -m pip install "Cython<3.1" buildozer
buildozer android debug
```

The APK is created in `bin/`.

## GitHub Actions
Push this project to a GitHub repository using the `main` or `master` branch.
The workflow `.github/workflows/android-apk.yml` builds a debug APK and uploads
`BMI-Calculator-debug-apk` as an artifact.

## Clinical scope
For adults aged 18+, categories use standard WHO adult BMI thresholds:
underweight <18.5, healthy weight 18.5–24.9, overweight 25.0–29.9,
and obesity >=30.0. For people under 18, this app deliberately does not apply
adult thresholds; clinical interpretation requires age- and sex-specific BMI
percentiles or z-scores. Gender is collected for the user's record and does not
change the adult BMI formula.

BMI is a screening measure and is not a diagnosis. The app does not provide
individualized medical treatment advice.
