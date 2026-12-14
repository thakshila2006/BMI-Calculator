import pytest
from src.bmi_core import calculate_bmi, classify_adult_bmi, recommendation_for

def test_bmi_calculation():
    assert calculate_bmi(70, 175) == pytest.approx(22.8571, rel=1e-4)

@pytest.mark.parametrize(("bmi", "category"), [
    (18.4, "Underweight"),
    (18.5, "Healthy weight"),
    (24.9, "Healthy weight"),
    (25, "Overweight"),
    (30, "Obesity"),
])
def test_adult_categories(bmi, category):
    assert classify_adult_bmi(bmi) == category

def test_invalid_height():
    with pytest.raises(ValueError):
        calculate_bmi(70, 0)

def test_child_assessment_notice():
    assert "under 18" in recommendation_for(22, 16)
