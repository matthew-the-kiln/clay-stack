import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

HOOK = pathlib.Path(__file__).resolve().parents[1] / "hooks" / "check-publish.py"
FAKE_CLAY = """#!/bin/sh
case "$4" in
  wf_flagged) echo '{"summary":{"nodes":[{"name":"<NC> Find Work Email"}]}}' ;;
  wf_clean) echo '{"summary":{"nodes":[{"name":"Find Work Email"}]}}' ;;
  *) exit 6 ;;
esac
"""


class PublishHookTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        clay = pathlib.Path(self.directory.name, "clay")
        clay.write_text(FAKE_CLAY)
        clay.chmod(0o755)

    def decision(self, command):
        event = json.dumps({"tool_name": "Bash", "tool_input": {"command": command}})
        environment = {**os.environ, "PATH": self.directory.name + os.pathsep + os.environ["PATH"]}
        output = subprocess.run(
            [sys.executable, "-I", "-B", str(HOOK)],
            input=event,
            env=environment,
            capture_output=True,
            text=True,
            check=True,
        ).stdout
        return json.loads(output)["hookSpecificOutput"]["permissionDecision"] if output else "pass"

    def test_flagged_workflow_is_denied(self):
        for command in [
            "clay workflows publish wf_flagged",
            "clay workflows publish --name 'July' wf_flagged",
            "clay workflows publish wf_clean && clay workflows publish wf_flagged",
        ]:
            self.assertEqual(self.decision(command), "deny", command)

    def test_uncheckable_publish_is_denied(self):
        for command in ['clay workflows publish "$ID"', "clay workflows publish wf_missing", "bash -c 'clay workflows publish wf_clean'"]:
            self.assertEqual(self.decision(command), "deny", command)

    def test_other_commands_pass(self):
        for command in ["clay workflows publish wf_clean", "clay workflows publish --help", "clay workflows list", "git status"]:
            self.assertEqual(self.decision(command), "pass", command)


if __name__ == "__main__":
    unittest.main()
