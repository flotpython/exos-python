---
jupytext:
  encoding: '# -*- coding: utf-8 -*-'
  text_representation:
    extension: .md
    format_name: myst
kernelspec:
  display_name: Python 3 (ipykernel)
  language: python
  name: python3
language_info:
  name: python
  nbconvert_exporter: python
  pygments_lexer: ipython3
short_title: full expression lang
title: "a small expression language: lexer, parser, eval"
authors:
  - Aurélien Noce
  - Thierry Parmentelat
---


+++

Licence CC BY-NC-ND, Thierry Parmentelat

+++

```{admonition} about this TP
this is a sequel to the `explang` TP; there, we only wrote the
**evaluator**, using classes, starting from an AST that was already
built for us.

here we tackle the **whole pipeline**, from a plain string down to a
value:

* **lexer**: turn a string of source code into a stream of tokens
* **parser**: turn that stream of tokens into an AST (here, plain tuples)
* **eval**: compute the value of that AST

and we do it with **plain functions** rather than classes; one day we
may merge the two exercises and revisit `eval` with an OOP approach on
top of this pipeline, but for now let's take it one step at a time.
```

+++

## the pipeline

we're building a tiny calculator that only knows about integers and the
4 operators `+ - * /`, with parentheses for grouping.

three stages, three files:

| stage | file        | signature         | input               | output                    |
|-------|-------------|--------------------|---------------------|---------------------------|
| lex   | `lexer.py`  | `tokenize(file)`   | a file-like object  | a generator of tokens (strings) |
| parse | `parser.py` | `parse(tokens)`    | a list of tokens    | an AST                    |
| eval  | `eval.py`   | `eval(ast)`        | an AST              | a number                  |

an AST node is either

* an `int` (a leaf), or
* a 3-tuple `(op, left, right)` where `op` is one of `"+" "-" "*" "/"`
  and `left`, `right` are themselves AST nodes

for example the expression `1 + 2 * 3` gets tokenized into

```python
['1', '+', '2', '*', '3']
```

then parsed into

```python
('+', 1, ('*', 2, 3))
```

and finally evaluates to `7`

+++

## the lexer

* **works on**: generators, string methods
* **the input**: any file-like object (an open file, or an `io.StringIO`)
  that contains a simple arithmetic expression, e.g.
  ```
  (1 + 2) * 30
  ```
* **todo**: write a generator function
  ```python
  def tokenize(file):
      ...
  ```
  that reads through `file` and `yield`s the tokens one at a time, as
  strings:
  * a run of digits becomes one token, e.g. `"30"`
  * each one of `+ - * / ( )` is its own token
  * whitespace (including newlines) is simply skipped

* **tip**: don't call `file.read(1)` in a loop (that's slow); instead
  **iterate** over `file` - which naturally yields lines - and then
  iterate over the characters of each line

* **bonus**: also write a small convenience helper
  ```python
  def tokenize_string(string):
      ...
  ```
  that wraps `string` in an `io.StringIO` and returns the list of
  tokens directly - handy for quick tests

```{code-cell} ipython3
def tokenize(file):
    ...

def tokenize_string(string):
    ...
```

```{code-cell} ipython3
# prune-cell

from lexer import tokenize, tokenize_string
```

and then you can check your code with

```{code-cell} ipython3
:tags: [raises-exception]

tokenize_string("1 + 2 * 3")
```

```{code-cell} ipython3
:tags: [raises-exception]

assert tokenize_string("1 + 2 * 3") == ['1', '+', '2', '*', '3']
```

```{code-cell} ipython3
:tags: [raises-exception]

assert tokenize_string("(1 + 2) * 30") == ['(', '1', '+', '2', ')', '*', '30']
```

```{code-cell} ipython3
:tags: [raises-exception]

# whitespace, including newlines, is not significant
assert tokenize_string("  12\n+\n  7 ") == ['12', '+', '7']
```

+++

## the parser

* **works on**: recursive-descent parsing, tuples

now that we can turn a string into a stream of tokens, we need to turn
that stream into an AST.

we use a classic **top-down (recursive-descent)** parser, with one
function per grammar rule; the grammar we implement is:

```
expr   := term (("+"|"-") term)*
term   := factor (("*"|"/") factor)*
factor := int | "(" expr ")"
```

* **todo**: write
  ```python
  def parse(tokens):
      ...
  ```
  that takes the **list** of tokens produced by the lexer, and returns
  the AST

  you will probably want to write it as a set of mutually recursive
  helper functions, all shaped like `tokens -> (ast, remaining_tokens)`:

  * `expr(tokens)`
  * `term(tokens)`
  * `factor(tokens)`

  `parse` itself just calls `expr` and makes sure there are no tokens
  left over

````{admonition} the trick

the traditional way to write this code is to have a 'cascade' of functions calling one another, as illustrated below (go full-width if that helps)

```{image} media/parse-stack-add-first.excalidraw.svg
```

with another input we'd see this instead:

```{image} media/parse-stack-mul-first.excalidraw.svg
```

the "lower" a rule sits in the call stack, the higher its precedence;
that's why `factor` (which handles parentheses) sits below `term`
(which handles `*` `/`), which itself sits below `expr` (which handles
`+` `-`)

````

And now it's your turn:

```{code-cell} ipython3
def parse(tokens):
    ...
```

```{code-cell} ipython3
# prune-cell

from parser import parse
```

```{code-cell} ipython3
:tags: [raises-exception]

parse(tokenize_string("1 + 2 * 3"))
```

```{code-cell} ipython3
:tags: [raises-exception]

assert parse(tokenize_string("1 + 2 * 3")) == ('+', 1, ('*', 2, 3))
```

```{code-cell} ipython3
:tags: [raises-exception]

# parentheses change the shape of the tree, not just the value
assert parse(tokenize_string("(1 + 2) * 3")) == ('*', ('+', 1, 2), 3)
```

```{code-cell} ipython3
:tags: [raises-exception]

# left-associativity: a - b - c is (a - b) - c, not a - (b - c)
assert parse(tokenize_string("10 - 2 - 3")) == ('-', ('-', 10, 2), 3)
```

+++

## eval

* **works on**: recursion, dict-as-a-switch

* **todo**: write
  ```python
  def eval(ast):
      ...
  ```
  that computes the value described by `ast`

```{code-cell} ipython3
def eval(ast):
    ...
```

```{code-cell} ipython3
# prune-cell

from eval import eval
```

```{code-cell} ipython3
:tags: [raises-exception]

assert eval(parse(tokenize_string("1 + 2 * 3"))) == 7
```

```{code-cell} ipython3
:tags: [raises-exception]

assert eval(parse(tokenize_string("(1 + 2) * 3"))) == 9
```

```{code-cell} ipython3
:tags: [raises-exception]

assert eval(parse(tokenize_string("10 - 2 - 3"))) == 5
```

```{code-cell} ipython3
:tags: [raises-exception]

assert eval(parse(tokenize_string("(30 + 40 + 50) * (20 - 15)"))) == 600
```

+++

## putting it all together

now that the 3 stages are in place, you can write a one-liner that goes
straight from source to value:

```{code-cell} ipython3
def run(string):
    return eval(parse(tokenize_string(string)))
```

```{code-cell} ipython3
:tags: [raises-exception]

assert run("2 * (3 + 4) - 5") == 9
```

+++

## going further (optional)

a few ways you could extend this toy language, if you want to keep going:

* support **unary minus**, e.g. `-3 + 4` or `-(1 + 2)`
* support **floats**, not just integers
* raise a proper, informative exception (instead of an obscure crash)
  when the input is malformed, e.g. `"1 +"` or `"(1 + 2"`
* replace the **list** of tokens with the **generator** returned by
  `tokenize` directly - does `parse` still work if it can only look one
  token ahead, and can't index or slice into it?

```{admonition} modalities
Once you're happy with your code, put it in `lexer.py`, `parser.py` and
`eval.py`, and import it from the notebook with e.g.
`from lexer import tokenize, tokenize_string` so you can test it here.

Don't forget to turn on **autoreload** so the notebook picks up your
edits without needing a kernel restart.
```
