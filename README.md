# mini-ty

**A tiny educational Python type checker, built twice: first in Python, then in Rust.**

This project was inspired by [Astral's `ty`](https://github.com/astral-sh/ty), a fast Python type checker and language server written in Rust.

The goal isn't to recreate `ty`. Instead, we want to understand the fundamental ideas behind static type checking by building a small working implementation ourselves.

## Why this project?

Consider this Python function:

```python
def calculate_price(quantity: int) -> int:
    return "one hundred"
```

Python allows this code to run, but the return value doesn't match the declared return type.

How can a tool detect this problem without executing the function?

We'll explore that question by building our own small type checker.

## Our journey

We'll work through four stages:

1. **Understand Python code** — Read source files and explore Python's Abstract Syntax Tree (AST).
2. **Build mini-ty in Python** — Inspect function annotations and implement basic type-checking rules.
3. **Explore Astral's `ty`** — Study selected parts of its real Rust implementation.
4. **Build mini-ty in Rust** — Reimplement the core functionality in Rust and compare both versions.

## Project structure

```text
mini-ty/
├── examples/       # Small experiments and learning steps
├── src/
│   └── mini_ty/    # Python implementation
├── rust/           # Rust implementation
├── tests/          # Tests
├── article/        # Step-by-step article
├── README.md
└── pyproject.toml
```

## Development approach

- One Git branch: `main`
- Numbered example files to show the learning progression
- Small, understandable steps
- Tests and working examples
- Documentation updated as the project evolves

## Current status

<sub>Project started: December 2026</sub>

- [x] Initial project structure
- [x] Python development environment
- [ ] Read Python source files
- [ ] Explore Python AST
- [ ] Build the Python type checker
- [ ] Explore Astral's Rust implementation
- [ ] Build the Rust version
- [ ] Compare both implementations

## Follow the learning journey

The accompanying article:

**[From Python to Rust: Building a Tiny Type Checker Inspired by Astral's `ty`](article/building-mini-ty.md)**

This is an educational project. It is not intended for production use or as a replacement for Astral's `ty`.