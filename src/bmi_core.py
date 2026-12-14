def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    if weight_kg <= 0:
        raise ValueError("Weight must be greater than zero.")
    if height_cm <= 0:
        raise ValueError("Height must be greater than zero.")
    if not 20 <= height_cm <= 260:
        raise ValueError("Enter a height between 20 and 260 cm.")
    if not 1 <= weight_kg <= 500:
        raise ValueError("Enter a weight between 1 and 500 kg.")
    height_m = height_cm / 100.0
    return weight_kg / (height_m * height_m)


def classify_adult_bmi(bmi: float) -> str:
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25:
        return "Healthy weight"
    if bmi < 30:
        return "Overweight"
    return "Obesity"


def recommendation_for(bmi: float, age: int) -> str:
    if age < 18:
        return ("Adult BMI categories are not suitable for people under 18. "
                "Ask a healthcare professional for an age- and sex-specific BMI assessment.")
    if bmi < 18.5:
        return ("Consider discussing nutrition and unintended weight loss with a healthcare "
                "professional. BMI alone cannot determine your nutritional status.")
    if bmi < 25:
        return ("Maintain balanced nutrition, regular physical activity and healthy sleep habits.")
    if bmi < 30:
        return ("Consider sustainable nutrition and activity habits. A healthcare professional "
                "can help assess your overall health and goals.")
    return ("Consider discussing your overall health and available support with a healthcare "
            "professional. BMI alone is not a diagnosis.")
