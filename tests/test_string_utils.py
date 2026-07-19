import pytest
from string_utils import StringUtils
from contextlib import nullcontext

class TestStrUtils:
    @pytest.mark.parametrize(
        "input_str, expected",
        [
            ("abc", "cba"),
            ("tommot", "tommot"),
            ("123", "321"),
        ]
    )
    def test_reverse_string(self, input_str, expected):
        utils = StringUtils()
        assert utils.reversed_string(input_str) == expected


    @pytest.mark.parametrize(
        "input_str, expected",
         [
            ("123", nullcontext()),
            (123456, pytest.raises(TypeError)),
            (None, pytest.raises(TypeError))
         ]
    )
    def test_reverse_string_error(self, input_str, expected):
        utils = StringUtils()
        with expected:
            utils.reversed_string(input_str)








    @pytest.mark.parametrize(
        "full_name, expected",
    [
            ("Kalas Alex", "KA"),
            ("Ivanov Ivan", "II"),
            ("", pytest.raises(ValueError)),

        ])
    def test_get_initials(self, full_name, expected):
        utils = StringUtils()
        if isinstance(expected, str):
            assert utils.get_initials(full_name) == expected
        else:
            with expected:
                utils.get_initials(full_name)