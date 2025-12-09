# openapi_tools/introspect.py

    import os
    import ast
    from pathlib import Path

    def find_fastapi_apps(base_path: str) -> list[str]:
        matches = []
        for py_file in Path(base_path).rglob("*.py"):
            if "venv" in py_file.parts or "__pycache__" in py_file.parts:
                continue
            try:
                tree = ast.parse(py_file.read_text())
                for node in ast.walk(tree):
                    if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call):
                        if getattr(node.value.func, "id", None) == "FastAPI":
                            for target in node.targets:
                                if isinstance(target, ast.Name):
                                    rel_module = str(py_file.relative_to(base_path)).replace("/", ".").replace(".py", "")
                                    matches.append(f"{rel_module}:{target.id}")
            except Exception:
                continue
        return matches
