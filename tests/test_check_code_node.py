import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "skills" / "cook-nodes"))

from check_code_node import find_problems


class CommentTests(unittest.TestCase):
    def test_clean_code_passes(self):
        self.assertEqual(find_problems("def handler(context):\n    return {'tag': '#1'}\n"), [])

    def test_full_line_and_trailing_comments_fail(self):
        source = "# top\ndef handler(context):\n    return {}  # trailing\n"
        self.assertEqual([line for line, _ in find_problems(source)], [1, 3])

    def test_docstring_fails(self):
        source = 'def handler(context):\n    """Explain."""\n    return {}\n'
        self.assertEqual([line for line, _ in find_problems(source)], [2])

    def test_unparsable_code_fails(self):
        self.assertTrue(find_problems("def handler(:\n"))

    def test_long_line_fails(self):
        source = "names = [" + "'name', " * 20 + "]\n"
        self.assertEqual([line for line, _ in find_problems(source)], [1])

    def test_direct_input_read_fails(self):
        source = "def handler(context):\n    return {'email': context.get_input('email')}\n"
        self.assertEqual([line for line, _ in find_problems(source)], [2])


def messages(source):
    return [message for _, message in find_problems(source)]


class NamingTests(unittest.TestCase):
    def test_well_named_code_passes(self):
        source = (
            "from enum import Enum\n"
            "MINIMUM_EMPLOYEES = 200\n"
            "class LeadStatus(Enum):\n"
            "    QUALIFIED = 'qualified'\n"
            "    TOO_SMALL = 'too_small'\n"
            "def handler(context):\n"
            "    get_input = context.get_input\n"
            "    employee_count = get_input('employee_count')\n"
            "    is_large = employee_count > MINIMUM_EMPLOYEES\n"
            "    status = LeadStatus.QUALIFIED if is_large else LeadStatus.TOO_SMALL\n"
            "    return {'status': status.value, 'crm_id': get_input('crm_id')}\n"
        )
        self.assertEqual(find_problems(source), [])

    def test_abbreviations_and_single_letters_fail(self):
        self.assertEqual(
            messages("emp_cnt = 1\nx = 2\n"),
            ["'emp_cnt' must use full words", "'x' must use full words"],
        )

    def test_camel_case_fails(self):
        self.assertEqual(messages("companyName = ''\n"), ["'companyName' must be snake_case"])

    def test_boolean_prefix(self):
        self.assertEqual(
            messages("qualified = 2 > 1\n"),
            ["boolean 'qualified' must start with is_ or has_"],
        )
        self.assertEqual(find_problems("has_email = bool('a')\n"), [])

    def test_enum_names(self):
        source = "from enum import Enum\nclass lead_status(Enum):\n    qualified = 1\n"
        self.assertEqual(
            messages(source),
            ["class 'lead_status' must be PascalCase", "enum value 'qualified' must be UPPER_CASE"],
        )


if __name__ == "__main__":
    unittest.main()
