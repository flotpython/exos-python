"""
Evaluator for the AST produced by parser.parse().

An AST node is either:
- an int (a leaf)
- a tuple (op, left, right) where op is one of "+", "-", "*", "/"
  and left, right are themselves AST nodes

### Example

    >>> from parser import parse
    >>> eval(parse("1 + 2 * 3".split()))
    7
    >>> eval(parse("( 1 + 2 ) * 3".split()))
    9
"""

OPERATORS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
}


def eval(ast):
    if isinstance(ast, int):
        return ast
    op, left, right = ast
    return OPERATORS[op](eval(left), eval(right))
