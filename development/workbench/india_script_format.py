"""Format the Clausewitz scripts emitted by the two India generators."""

import re


_TOKEN = re.compile(
    r'"(?:\\.|[^"\\])*"|#[^\r\n]*|\?=|!=|<=|>=|[{}=<>]|(?:(?![!?]=)[^\s{}#"=<>])+'
)
_OPERATORS = {"=", "?=", "!=", "<", ">", "<=", ">="}


def format_script(text):
    """Put each statement on its own line, keeping comments and quoted text."""
    matches = list(_TOKEN.finditer(text))
    previous_end = 0
    for match in matches:
        if text[previous_end : match.start()].strip():
            raise ValueError(
                "Unrecognised script text before offset " + str(match.start())
            )
        previous_end = match.end()
    if text[previous_end:].strip():
        raise ValueError("Unrecognised text at end of script")
    tokens = [match.group() for match in matches]
    lines = []
    depth = 0
    i = 0

    while i < len(tokens):
        start = i
        token = tokens[i]
        if depth == 0 and i and tokens[i - 1] == "}" and lines:
            lines.append("")
        if token == "}":
            depth -= 1
            if depth < 0:
                raise ValueError("Unexpected closing brace")

        # A scalar assignment or the header of a named block.
        if i + 2 < len(tokens) and tokens[i + 1] in _OPERATORS:
            i += 3
            if tokens[i - 1] != "{" and i < len(tokens) and tokens[i] == "{":
                # Typed literal, e.g. color = rgb { ... }.
                i += 1
        else:
            i += 1

        opens = tokens[i - 1] == "{"
        line = " ".join(tokens[start:i])
        # Keep an end-of-line comment on the statement it originally followed.
        if i < len(tokens) and tokens[i].startswith("#"):
            gap = text[matches[i - 1].end() : matches[i].start()]
            if "\n" not in gap and "\r" not in gap:
                line += " " + tokens[i]
                i += 1
        lines.append("    " * depth + line)
        if opens:
            depth += 1

    if depth:
        raise ValueError("Unclosed block")
    formatted = "\n".join(lines) + "\n"
    if _TOKEN.findall(formatted) != tokens:
        raise ValueError("Formatting changed a script token or comment")
    return formatted
