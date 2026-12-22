import json
import pathlib
import re
import sys

HOOKS = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HOOKS))
sys.path.insert(0, str(HOOKS.parent / "skills" / "cook-nodes"))

from check_code_node import find_problems
from shell_words import is_separator, split_words

SAVE_COMMAND = re.compile(r"\bclay[\"']?\s+workflows\s+nodes\s+(create|update|insert)\b")
UNREADABLE = (
    "clay-stack cannot read the node input, so it cannot check the code. Write the JSON to a "
    "file first, in a separate command, then pass its absolute path to --input."
)


def node_inputs(words):
    for start in range(len(words) - 3):
        if pathlib.Path(words[start]).name != "clay" or words[start + 1 : start + 3] != ["workflows", "nodes"]:
            continue
        if words[start + 3] not in ("create", "update", "insert"):
            continue
        arguments = []
        for word in words[start + 4 :]:
            if is_separator(word):
                break
            arguments.append(word)
        yield arguments


def input_value(arguments):
    for position, argument in enumerate(arguments):
        if argument == "--input":
            return arguments[position + 1] if position + 1 < len(arguments) else "-"
        if argument.startswith("--input="):
            return argument.partition("=")[2]
    return None


def load_input(value, directory):
    if value.lstrip().startswith("{"):
        return json.loads(value)
    if value == "-":
        raise ValueError("input comes from stdin")
    return json.loads((pathlib.Path(directory) / value).read_text(encoding="utf-8"))


def find_code(payload):
    if isinstance(payload, dict):
        for key, value in payload.items():
            if key == "code" and isinstance(value, str):
                yield value
            else:
                yield from find_code(value)
    elif isinstance(payload, list):
        for item in payload:
            yield from find_code(item)


def denial_reason(command, directory):
    if not SAVE_COMMAND.search(command):
        return None
    try:
        invocations = [arguments for arguments in node_inputs(split_words(command)) if "--help" not in arguments]
        if not invocations:
            return None if "--help" in command else UNREADABLE
        problems = []
        for arguments in invocations:
            value = input_value(arguments)
            if value is None:
                continue
            for code in find_code(load_input(value, directory)):
                problems += [f"line {line}: {problem}" for line, problem in find_problems(code)]
    except (ValueError, OSError):
        return UNREADABLE
    if problems:
        return "clay-stack code check failed, so nothing was saved. Fix and save again.\n" + "\n".join(problems)
    return None


def main():
    try:
        event = json.load(sys.stdin)
        command = event["tool_input"]["command"]
    except (ValueError, KeyError, TypeError):
        return
    reason = denial_reason(command, event.get("cwd", "."))
    if reason:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }}))


if __name__ == "__main__":
    main()
