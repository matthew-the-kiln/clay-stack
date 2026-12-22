import ast
import io
import re
import sys
import tokenize

ABBREVIATIONS = {
    "acc", "addr", "amt", "arr", "attr", "cfg", "cnt", "co", "ctx", "cur", "desc", "dict",
    "dom", "elem", "emp", "err", "fn", "func", "idx", "info", "lst", "msg", "num", "obj",
    "org", "params", "pct", "prev", "qty", "req", "res", "resp", "ret", "str", "temp",
    "tmp", "val", "var",
}
MAXIMUM_LINE_LENGTH = 100
PROVIDED_BY_CLAY = {"handler", "context", "_"}
SNAKE_CASE = re.compile(r"_*[a-z][a-z0-9]*(_[a-z0-9]+)*_*")
UPPER_CASE = re.compile(r"_*[A-Z][A-Z0-9]*(_[A-Z0-9]+)*")
PASCAL_CASE = re.compile(r"_*([A-Z][a-z0-9]*)+")
BOOLEAN_CALLS = {"bool", "isinstance", "any", "all", "startswith", "endswith", "isdigit"}


def find_problems(source):
    try:
        tree = ast.parse(source)
        tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))
    except (SyntaxError, tokenize.TokenError) as error:
        return [(getattr(error, "lineno", None) or 1, "code does not parse")]
    comments = [(token.start[0], "comment") for token in tokens if token.type == tokenize.COMMENT]
    docstrings = [
        (node.lineno, "docstring or standalone string")
        for node in ast.walk(tree)
        if isinstance(node, ast.Expr)
        and isinstance(node.value, ast.Constant)
        and isinstance(node.value.value, str)
    ]
    long_lines = [
        (number, "line too long, put one argument per line")
        for number, line in enumerate(source.splitlines(), start=1)
        if len(line) > MAXIMUM_LINE_LENGTH
    ]
    direct_reads = [
        (node.lineno, "start handler with get_input = context.get_input and call get_input")
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "get_input"
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == "context"
    ]
    return sorted(comments + docstrings + long_lines + direct_reads + find_naming_problems(tree))


def is_enum(node):
    bases = [getattr(base, "attr", getattr(base, "id", "")) for base in node.bases]
    return any(base.endswith(("Enum", "Flag")) for base in bases)


def is_boolean(value):
    if isinstance(value, ast.Compare):
        return True
    if isinstance(value, ast.UnaryOp):
        return isinstance(value.op, ast.Not)
    if isinstance(value, ast.Constant):
        return isinstance(value.value, bool)
    if isinstance(value, ast.Call):
        return getattr(value.func, "attr", getattr(value.func, "id", "")) in BOOLEAN_CALLS
    return False


def is_annotated_bool(annotation):
    return isinstance(annotation, ast.Name) and annotation.id == "bool"


def defined_names(tree):
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            yield node.name, node.lineno, is_annotated_bool(node.returns)
        elif isinstance(node, ast.arg):
            yield node.arg, node.lineno, is_annotated_bool(node.annotation)
        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            yield node.id, node.lineno, False
        if isinstance(node, ast.Assign) and is_boolean(node.value):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    yield target.id, node.lineno, True
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            if is_annotated_bool(node.annotation):
                yield node.target.id, node.lineno, True


def find_naming_problems(tree):
    problems = set()
    enum_members = set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.ClassDef):
            continue
        if not PASCAL_CASE.fullmatch(node.name):
            problems.add((node.lineno, f"class '{node.name}' must be PascalCase"))
        if not is_enum(node):
            continue
        for statement in node.body:
            if not isinstance(statement, (ast.Assign, ast.AnnAssign)):
                continue
            targets = statement.targets if isinstance(statement, ast.Assign) else [statement.target]
            for target in targets:
                if isinstance(target, ast.Name):
                    enum_members.add((target.id, target.lineno))
                    if not UPPER_CASE.fullmatch(target.id):
                        problems.add((target.lineno, f"enum value '{target.id}' must be UPPER_CASE"))
    for name, line, holds_boolean in defined_names(tree):
        if name in PROVIDED_BY_CLAY or (name, line) in enum_members:
            continue
        is_constant = UPPER_CASE.fullmatch(name) is not None and len(name) > 1
        if not is_constant and not SNAKE_CASE.fullmatch(name):
            problems.add((line, f"'{name}' must be snake_case"))
        words = [word for word in name.lower().split("_") if word]
        if len(name) == 1 or ABBREVIATIONS.intersection(words):
            problems.add((line, f"'{name}' must use full words"))
        if holds_boolean and words and words[0] not in ("is", "has"):
            problems.add((line, f"boolean '{name}' must start with is_ or has_"))
    return sorted(problems)


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: check_code_node.py <file>")
    with open(sys.argv[1], encoding="utf-8") as file:
        problems = find_problems(file.read())
    for line, problem in problems:
        print(f"line {line}: {problem}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
