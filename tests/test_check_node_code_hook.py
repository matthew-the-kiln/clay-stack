import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

HOOK = pathlib.Path(__file__).resolve().parents[1] / "hooks" / "check-node-code.py"
GOOD = "def handler(context):\n    get_input = context.get_input\n    return {'email': get_input('email')}\n"
BAD = "def handler(context):\n    return {}  # note\n"
UPDATE = "clay workflows nodes update wf_1 wfn_1 --input "


def decision(command, directory="."):
    event = json.dumps({"tool_name": "Bash", "tool_input": {"command": command}, "cwd": directory})
    output = subprocess.run(
        [sys.executable, "-I", "-B", str(HOOK)], input=event, capture_output=True, text=True, check=True
    ).stdout
    return json.loads(output)["hookSpecificOutput"]["permissionDecision"] if output else "pass"


def inline(code):
    return "'" + json.dumps({"code": code}).replace("'", "'\\''") + "'"


class HookTests(unittest.TestCase):
    def test_good_code_passes(self):
        self.assertEqual(decision(UPDATE + inline(GOOD)), "pass")

    def test_bad_code_is_denied(self):
        self.assertEqual(decision(UPDATE + inline(BAD)), "deny")

    def test_file_input_is_checked(self):
        with tempfile.TemporaryDirectory() as directory:
            pathlib.Path(directory, "node.json").write_text(json.dumps({"step": {"code": BAD}}))
            command = "clay workflows nodes insert wf_1 --input node.json"
            self.assertEqual(decision(command, directory), "deny")

    def test_unreadable_input_is_denied(self):
        for command in [UPDATE + "-", UPDATE + "missing.json", UPDATE + '"$(cat node.json)"']:
            self.assertEqual(decision(command), "deny", command)

    def test_second_command_is_checked(self):
        command = f"{UPDATE}{inline(GOOD)} && {UPDATE}{inline(BAD)}"
        self.assertEqual(decision(command), "deny")

    def test_other_commands_pass(self):
        for command in [
            UPDATE + "'{\"name\": \"Normalize Email\"}'",
            "clay workflows nodes update --help",
            "clay workflows nodes get wf_1 wfn_1",
            "git status",
        ]:
            self.assertEqual(decision(command), "pass", command)


if __name__ == "__main__":
    unittest.main()
