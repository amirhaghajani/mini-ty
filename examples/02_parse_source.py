import ast
from pathlib import Path

source_file = Path("examples/samples/example.py")
source_code = source_file.read_text()

tree = ast.parse(source_code)

print(ast.dump(tree, indent=4))