import pytest
from eva_data_analysis import text_to_duration, calculate_crew_size


def test_text_to_duration_integer():
    assert text_to_duration("10:00") == 10


def test_text_to_duration_float():
    assert text_to_duration("10:20") == pytest.approx(10.3333333)


def test_calculate_crew_size():
    """Test the calculate_crew_size function with typical values and edge cases"""
    
    # Crew size of 1
    assert calculate_crew_size("Smith;") == 1

    # Crew size of 2
    assert calculate_crew_size("Smith;Jones;") == 2


def test_calculate_crew_size_edge_cases():
    """Test the calculate_crew_size function with edge cases"""
    # No data
    assert calculate_crew_size("") is None

    # String without semicolons
    assert calculate_crew_size("Smith") == 0
