"""
Our lexer.

It takes a file-like object (anything iterable that yields lines, e.g.
an io.StringIO or an open file) and returns a generator of tokens,
compatible with what parser.parse() expects: strings like
"12", "+", "-", "*", "/", "(", ")".

### Example

    >>> import io
    >>> list(tokenize(io.StringIO("1 + 2 * 3")))
    ['1', '+', '2', '*', '3']

    >>> list(tokenize(io.StringIO("(1 + 2) * 30")))
    ['(', '1', '+', '2', ')', '*', '30']

    >>> tokenize_string("1 + 2 * 3")
    ['1', '+', '2', '*', '3']
"""

import io


def tokenize(file):
    # iterate over the file (which yields lines) and then over each
    # line's characters; faster than calling .read(1) in a loop
    def chars():
        for line in file:
            yield from line

    # digits of the number currently being read
    digits = ""

    for c in chars():
        if c.isdigit():
            # accumulate; we don't know yet if the number is over
            digits += c
            continue

        # here the current character is not a digit
        # so if we had a number in progress, it is now complete
        if digits:
            yield digits
            digits = ""

        if c.isspace():
            continue

        if c in "+-*/()":
            yield c
            continue

        raise SyntaxError(f"unexpected character: {c!r}")

    # don't forget a number left in progress at end of file
    if digits:
        yield digits


def tokenize_string(string):
    # convenience wrapper for quick tests / interactive use
    return list(tokenize(io.StringIO(string)))
