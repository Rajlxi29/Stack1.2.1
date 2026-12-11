
import ast
import json

from pathlib import Path
from src.utils.config import REPO_DIR, PROCESSED_DIR


class CodeAnalyzer(ast.NodeVisitor):

    def __init__(self, file_path):
        self.file_path = str(file_path)
        self.classes = []
        self.functions = []
        self.imports = []
        self.function_calls = []
        self.current_class = None
        self.current_function = None

    # Extract class definitions
    def visit_ClassDef(self, node):
        class_info = {
            "name": node.name,
            "file": self.file_path,
            "line": node.lineno,
            "methods": []
        }

        self.classes.append(class_info)

        previous_class = self.current_class
        self.current_class = node.name

        self.generic_visit(node)

        self.current_class = previous_class

    # Extract function definitions
    def visit_FunctionDef(self, node):
        function_info = {
            "name": node.name,
            "file": self.file_path,
            "line": node.lineno,
            "class": self.current_class,
            "arguments": [
                arg.arg for arg in node.args.args
            ]
        }

        self.functions.append(function_info)

        if self.current_class:
            for class_info in self.classes:
                if class_info["name"] == self.current_class:
                    class_info["methods"].append(node.name)

        previous_function = self.current_function
        self.current_function = node.name

        self.generic_visit(node)

        self.current_function = previous_function

    # Handle async functions
    def visit_AsyncFunctionDef(self, node):
        self.visit_FunctionDef(node)

    # Extract imports
    def visit_Import(self, node):
        for alias in node.names:
            self.imports.append({
                "module": alias.name,
                "alias": alias.asname,
                "file": self.file_path
            })

    def visit_ImportFrom(self, node):
        self.imports.append({
            "module": node.module or "",
            "names": [alias.name for alias in node.names],
            "file": self.file_path
        })

    # Extract function calls
    def visit_Call(self, node):
        if isinstance(node.func, ast.Name):
            call_name = node.func.id

        elif isinstance(node.func, ast.Attribute):
            call_name = node.func.attr

        else:
            call_name = "unknown"

        self.function_calls.append({
            "name": call_name,
            "file": self.file_path,
            "line": node.lineno,
            "called_from": self.current_function
        })

        self.generic_visit(node)


def analyze_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            source_code = file.read()

        tree = ast.parse(source_code)

        analyzer = CodeAnalyzer(file_path)
        analyzer.visit(tree)

        return {
            "file": str(file_path),
            "classes": analyzer.classes,
            "functions": analyzer.functions,
            "imports": analyzer.imports,
            "function_calls": analyzer.function_calls
        }

    except (SyntaxError, UnicodeDecodeError) as error:
        print(f"Could not parse {file_path}: {error}")
        return None


def analyze_repository():
    analysis_results = []

    for file_path in REPO_DIR.rglob("*.py"):

        # Skip virtual environments and Git internals
        if any(
            part in {".git", "venv", "genv", "__pycache__"}
            for part in file_path.parts
        ):
            continue

        result = analyze_file(file_path)

        if result:
            analysis_results.append(result)

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    output_file = PROCESSED_DIR / "code_analysis.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(
            analysis_results,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"Analyzed {len(analysis_results)} Python files.")
    print(f"Output saved to: {output_file}")

    return analysis_results


if __name__ == "__main__":
    analyze_repository()
