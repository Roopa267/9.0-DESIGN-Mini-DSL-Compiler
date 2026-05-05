import re

# ---------------- LEXER ----------------
def lexer(code):
    tokens = []
    token_spec = [
        ("NUMBER", r"\d+"),
        ("ID", r"[a-zA-Z]+"),
        ("ASSIGN", r"="),
        ("PLUS", r"\+"),
        ("SKIP", r"[ \t]+"),
        ("NEWLINE", r"\n"),
    ]

    tok_regex = "|".join(f"(?P<{name}>{pattern})" for name, pattern in token_spec)

    for match in re.finditer(tok_regex, code):
        kind = match.lastgroup
        value = match.group()

        if kind == "SKIP" or kind == "NEWLINE":
            continue
        tokens.append((kind, value))

    return tokens


# ---------------- PARSER ----------------
def parser(tokens):
    ast = []
    i = 0

    while i < len(tokens):
        if tokens[i][0] == "ID":
            var = tokens[i][1]
            i += 1

            if tokens[i][0] == "ASSIGN":
                i += 1

                left = tokens[i][1]
                i += 1

                if i < len(tokens) and tokens[i][0] == "PLUS":
                    i += 1
                    right = tokens[i][1]
                    i += 1
                    ast.append(("ADD", var, left, right))
                else:
                    ast.append(("ASSIGN", var, left))
        else:
            i += 1

    return ast


# ---------------- IR GENERATION ----------------
def generate_ir(ast):
    ir = []
    for node in ast:
        if node[0] == "ASSIGN":
            ir.append(f"{node[1]} = {node[2]}")
        elif node[0] == "ADD":
            ir.append(f"{node[1]} = {node[2]} + {node[3]}")
    return ir


# ---------------- MAIN ----------------
code = """
x = 5
y = x + 3
"""

tokens = lexer(code)
print("\nTokens:")
print(tokens)

ast = parser(tokens)
print("\nAST:")
print(ast)

ir = generate_ir(ast)
print("\nIntermediate Code:")
for line in ir:
    print(line)