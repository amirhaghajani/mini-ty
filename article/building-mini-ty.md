# From Python to Rust: Building a Tiny Type Checker Inspired by Astral's `ty`

## 1. The News That Started This Project

On December 1, 2026, Astral announced the stable 1.0 release of [`ty`](https://github.com/astral-sh/ty), its Python type checker and language server.

One detail immediately caught our attention: **`ty` is written in Rust, but its job is to understand Python code.**

Astral reports impressive performance improvements, advanced type inference, and adoption across millions of lines of Python code at OpenAI.

We didn't just want to try another Python tool. We wanted to understand what happens inside it.

How does a program read Python code, understand its structure, and detect that a function promises to return an integer but actually returns a string?

And how does a Rust application perform this analysis so efficiently?

## 2. Our Idea: Build First, Then Explore Rust

Instead of starting with the production implementation, we'll build a tiny type checker ourselves.

We'll call it **mini-ty**.

We'll start with Python to understand the fundamentals, then explore selected parts of Astral's real Rust implementation. Finally, we'll reimplement our small type checker in Rust.

Consider this example:

```python
def calculate_price(quantity: int) -> int:
    return "one hundred"
```

Python allows this code to run, but a static type checker should detect that the returned string doesn't match the declared return type.

Our goal is to understand how to detect that problem without executing the function.

**This is not an attempt to recreate Astral's `ty`.** It's a practical way to understand the ideas behind static type checking, explore a real production codebase, and experience implementing the same core idea in two different programming languages.

## 3. The Journey

We'll follow four milestones:

1. **Understand Python code:** Read source files and explore Python's Abstract Syntax Tree (AST).
2. **Build mini-ty in Python:** Find functions, inspect annotations, and implement basic type-checking rules.
3. **Explore Astral's `ty`:** Install Rust and investigate selected parts of the real production implementation.
4. **Build mini-ty in Rust:** Reimplement our small type checker's core functionality in Rust and compare both implementations.

At the end, we'll have two working educational implementations and a better understanding of how a production-grade type checker is built.

## 4. Preparing the Project

We'll use:

- WSL with Ubuntu
- Python 3.12 or newer
- `uv` for Python project and dependency management
- Git for version control
- Rust, introduced when we reach the Rust milestones

Our project structure:

```text
mini-ty/
├── examples/
├── src/
│   └── mini_ty/
├── rust/
├── tests/
├── article/
│   └── building-mini-ty.md
├── README.md
└── pyproject.toml
```

We'll keep all examples on one Git branch and use numbered files to make each learning step visible.

We'll also maintain this article as we build the project, including the code, terminal output, mistakes, and explanations.

## 5. Let's Start

Our first task is deliberately simple: read a Python source file.

Before checking types, we need to understand how a program can read another program.

We'll build this project one small step at a time, and eventually use what we learn in Python to build the same little tool in Rust.

## 6. Reading a Python Source File

Our first experiment is simple: read another Python file and display its contents.

We created `examples/samples/example.py`:

```python
def calculate_price(quantity: int) -> int:
    return "one hundred"


def add(a: int, b: int) -> int:
    return a + b
```

Then we created `examples/01_read_source.py`:

```python
from pathlib import Path

source_file = Path("examples/samples/example.py")

source_code = source_file.read_text()

print(source_code)
```

There are two important objects here:

- `source_file` is a `Path` object representing the file's location.
- `source_code` is a string (`str`) containing the file's contents.

At this point, we haven't analyzed or understood the Python code. We've only read it as text.

That's our starting point.

## 7. From Source Code to AST

Reading source code gives us a string, but a type checker needs to understand the structure of the program.

Python provides a built-in module called `ast` (Abstract Syntax Tree) that can parse source code and represent its structure.

We created `examples/02_parse_source.py`:

```python
import ast
from pathlib import Path

source_file = Path("examples/samples/example.py")
source_code = source_file.read_text()

tree = ast.parse(source_code)

print(ast.dump(tree, indent=4))
```

The important operation is:

```python
tree = ast.parse(source_code)
```

It takes our source code string and returns an AST.

We can display that structure using:

```python
print(ast.dump(tree, indent=4))
```

The output contains nodes such as:

```text
Module(
    body=[
        FunctionDef(
            name='calculate_price',
            ...
        )
    ]
)
```

This is a major change in how we work with the source code.

Instead of treating the program as plain text, we can now inspect its individual components.

### What is a FunctionDef?

For example:

```python
def add(a: int, b: int) -> int:
    return a + b
```

Python represents this function using a `FunctionDef` node.

That node contains information such as:

- `name`: the function name.
- `args`: the function parameters.
- `body`: the statements inside the function.
- `returns`: the return type annotation.
- `decorator_list`: the function's decorators.

The body is also represented by AST nodes, not just stored as a string.

This is exactly what we need for our future type checker: the ability to inspect functions, their parameters, annotations, and return statements.

### An important compiler connection

This experiment connects directly to concepts from compiler design:

- Lexical analysis turns characters into tokens.
- Parsing analyzes the grammar and constructs a syntax tree.
- Semantic analysis checks whether the program makes sense according to language rules.

Python's `ast.parse()` handles the parsing step for us. Later, we'll implement a small part of semantic analysis ourselves: type checking.

At this point, we have parsed the source code, but we haven't checked any types yet.

## 8. Inspecting AST Nodes

Now that we can parse Python source code into an AST, let's inspect its top-level nodes.

Our previous example contained only two function definitions. This time, we want to see what happens when a Python file contains different kinds of statements.

We created a new sample file, `examples/samples/example_03.py`:

```python
price = 100

class Product:
    pass


def calculate_price(quantity: int) -> int:
    return "one hundred"


def add(a: int, b: int) -> int:
    return a + b
```

Notice that we have an assignment, a class, and two functions.

We created `examples/03_inspect_ast.py`:

```python
import ast
from pathlib import Path

source_file = Path("examples/samples/example_03.py")
source_code = source_file.read_text()

tree = ast.parse(source_code)

for node in tree.body:
    print("Node type:", type(node).__name__)

    if isinstance(node, ast.FunctionDef):
        print("Function name:", node.name)

    print("---")
```

Run it:

```bash
uv run examples/03_inspect_ast.py
```

The output is:

```text
Node type: Assign
---
Node type: ClassDef
---
Node type: FunctionDef
Function name: calculate_price
---
Node type: FunctionDef
Function name: add
---
```

### Understanding the results

We discovered three important things.

**1. `tree.body` is a list of AST nodes.**

A Python module can contain multiple top-level statements: assignments, imports, classes, functions, and more.

That's why Python stores these statements in a list rather than expecting a single entry point.

**2. Different statements have different node types.**

For example:

- `Assign` represents an assignment.
- `ClassDef` represents a class definition.
- `FunctionDef` represents a function definition.

**3. `isinstance()` helps us identify specific nodes.**

```python
if isinstance(node, ast.FunctionDef):
    print("Function name:", node.name)
```

We use this condition because we only want function definitions.

Not every AST node has a `.name` attribute. By checking its type first, we can safely access attributes specific to function definitions.

### Why does this matter for mini-ty?

Eventually, our type checker needs to find functions, inspect their parameters, understand their annotations, and analyze their return statements.

We now know how to find function definitions in a Python file.

**Next, we'll explore what's inside a `FunctionDef` node.**