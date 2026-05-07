from eva_data_analysis import text_to_duration


def test_text_to_duration_integer():
    assert text_to_duration("10:00") == 10


def test_text_to_duration_float():
    assert text_to_duration("10:15") == 10.25


if __name__ == "__main__":
    test_text_to_duration_integer()
    test_text_to_duration_float()
