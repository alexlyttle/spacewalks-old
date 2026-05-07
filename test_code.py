from eva_data_analysis import text_to_duration


def test_text_to_duration_integer():
    input_value = "10:00"
    result = text_to_duration(input_value)
    print(f"text_to_duration('10:00') == 10? {result}")


if __name__ == "__main__":
    test_text_to_duration_integer()
