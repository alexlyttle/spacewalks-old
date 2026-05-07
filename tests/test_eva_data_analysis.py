import pytest
from eva_data_analysis import text_to_duration, calculate_crew_size


def test_text_to_duration_integer():
    assert text_to_duration("10:00") == 10


def test_text_to_duration_float():
    assert text_to_duration("10:20") == pytest.approx(10.3333333)


@pytest.mark.parametrize(
    "crew,expected",
    [
        ("Smith;", 1),
        ("Smith;Jones;", 2),
    ]
)
def test_calculate_crew_size(crew, expected):
    """Test the calculate_crew_size function with typical values and edge cases"""
    assert calculate_crew_size(crew) == expected


def test_calculate_crew_size_edge_cases():
    """Test the calculate_crew_size function with edge cases"""
    # No data
    assert calculate_crew_size("") is None

    # String without semicolons
    assert calculate_crew_size("Smith") == 0
