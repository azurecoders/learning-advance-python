from pathlib import Path

# * Current Directory

print(Path.cwd())

# * Home Directory

print(Path.home())

# * Create path

file = Path("notes-path.txt")
# file.touch()

print(file.exists())

print(file.is_file())

print(file.is_dir())

print(file.read_text())

# print(file.write_text("Hello"))

# Path("uploads").mkdir()

# Path("data/images").mkdir(parents=True)

# for file in Path(".").iterdir():
#     print(file)

# for file in Path(".").glob("*.py"):
#     print(file)
