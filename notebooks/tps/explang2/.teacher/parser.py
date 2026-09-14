"""
Our top-down parser.

A small illustration of how parentheses affect evaluation order.

Note the trick behind this style of writing: the "lower" you are in the
call stack, the higher your precedence!

### Examples

    >>> parse("1 + 2 * 3".split())
    ('+', 1, ('*', 2, 3))

    >>> parse("( 1 + 2 ) * 3".split())
    ('*', ('+', 1, 2), 3)
"""


def parse(tokens):
    # here we unpack the result of expr()
    # all the helper functions have the shape: tokens -> (ast, remaining_tokens)
    # if we didn't consume everything this will blow up... but for an
    # example like this, we don't care...
    ast, rest = expr(tokens)
    assert rest == []
    return ast


##
# expr := term (("+"|"-") term)*
##

def expr(tokens):
    left, rest = term(tokens)  # the left-hand term
    return expr_tail(left, rest)


# if we find a + or a - we parse the right-hand side
def expr_tail(left, tokens):
    if tokens and tokens[0] in ("+", "-"):
        op, *rest = tokens
        right, rest = term(rest)
        return expr_tail((op, left, right), rest)
    # otherwise it's a noop
    return left, tokens


##
# term := factor (("*"|"/") factor)*
##

def term(tokens):
    left, rest = factor(tokens)  # the left-hand term
    return term_tail(left, rest)


# same idea as above, with * and / this time
def term_tail(left, tokens):
    if tokens and tokens[0] in ("*", "/"):
        op, *rest = tokens
        right, rest = factor(rest)
        return term_tail((op, left, right), rest)
    return left, tokens


##
# factor := int | "(" expr ")"
##

def factor(tokens):
    if not tokens:
        raise SyntaxError("missing token")

    head, *rest = tokens

    # for an integer, return its value
    if head.lstrip("-").isdigit():
        return int(head), rest

    # parentheses: first match the opening one
    if head == "(":
        # then any expression
        e, rest = expr(rest)
        # we should find a closing parenthesis, otherwise we blow up
        if rest and rest[0] == ")":
            return e, rest[1:]
        raise SyntaxError("expected ')'")

    raise SyntaxError(f"unexpected or missing token: {tokens!r}")
