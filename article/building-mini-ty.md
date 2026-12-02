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