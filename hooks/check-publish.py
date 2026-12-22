import json
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from shell_words import is_separator, split_words

PUBLISH_COMMAND = re.compile(r"\bclay[\"']?\s+workflows\s+publish\b")
WORKFLOW_ID = re.compile(r"wf_[A-Za-z0-9_-]+")
FLAG = "<NC>"
UNCHECKED = (
    "clay-stack could not check this workflow for <NC> nodes, so it was not published. Run "
    "`clay workflows publish <workflowId>` on its own, with the id written out."
)


def published_workflows(words):
    for start in range(len(words) - 2):
        if pathlib.Path(words[start]).name != "clay" or words[start + 1 : start + 3] != ["workflows", "publish"]:
            continue
        arguments = []
        for word in words[start + 3 :]:
            if is_separator(word):
                break
            arguments.append(word)
        if "--help" not in arguments:
            yield next((word for word in arguments if WORKFLOW_ID.fullmatch(word)), None)


def flagged_nodes(workflow_id):
    output = subprocess.run(
        ["clay", "workflows", "graph", "get", workflow_id],
        capture_output=True,
        text=True,
        check=True,
        timeout=30,
    ).stdout
    nodes = json.loads(output)["summary"]["nodes"]
    return [node["name"] for node in nodes if FLAG.lower() in (node.get("name") or "").lower()]


def denial_reason(command):
    if not PUBLISH_COMMAND.search(command):
        return None
    try:
        workflow_ids = list(published_workflows(split_words(command)))
        if not workflow_ids:
            return None if "--help" in command else UNCHECKED
        flagged = []
        for workflow_id in workflow_ids:
            if workflow_id is None:
                return UNCHECKED
            flagged += flagged_nodes(workflow_id)
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError):
        return UNCHECKED
    if flagged:
        names = ", ".join(flagged)
        return f"clay-stack: not published. These nodes still need clarification: {names}. Use back-burner."
    return None


def main():
    try:
        event = json.load(sys.stdin)
        command = event["tool_input"]["command"]
    except (ValueError, KeyError, TypeError):
        return
    reason = denial_reason(command)
    if reason:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }}))


if __name__ == "__main__":
    main()
