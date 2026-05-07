from eva_data_analysis import text_to_duration


def test_text_to_duration_integer():
    input_value = "10:00"
    test_result = text_to_duration(input_value) == 10
    print(f"text_to_duration('10:00') == 10? {test_result}")


if __name__ == "__main__":
    test_text_to_duration_integer()
