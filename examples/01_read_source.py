from pathlib import Path

source_file = Path("examples/samples/example.py")

source_code = source_file.read_text()

print(source_code)

print('\n\n')
print(type(source_file))
print(type(source_code))