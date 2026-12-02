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