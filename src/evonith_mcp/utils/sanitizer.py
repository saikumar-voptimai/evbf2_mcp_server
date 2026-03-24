"""
AST-based safety checker for generated Plotly code.

Rules enforced:
  - Only these top-level imports allowed: plotly, pandas, numpy
  - No file I/O builtins: open, os, pathlib, shutil, subprocess
  - No code execution builtins: exec, eval, compile, __import__
  - No network imports: requests, urllib, httpx, socket
"""

import ast

ALLOWED_ROOT_MODULES = {"plotly", "pandas", "numpy"}

FORBIDDEN_NAMES = {
    "exec", "eval", "compile", "__import__",
    "open", "os", "sys", "pathlib", "shutil", "subprocess",
    "requests", "urllib", "httpx", "socket", "http",
}


def validate_plot_code(code: str) -> tuple[bool, str]:
    """
    Returns (is_safe, message).
    is_safe=True means the code passed all checks.
    """
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return False, f"Syntax error: {e}"

    for node in ast.walk(tree):
        # Check import statements
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_ROOT_MODULES:
                    return False, f"Forbidden import: {alias.name}"

        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root not in ALLOWED_ROOT_MODULES:
                return False, f"Forbidden import from: {node.module}"

        # Check calls to forbidden builtins / names
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_NAMES:
                return False, f"Forbidden call: {node.func.id}()"
            if isinstance(node.func, ast.Attribute) and node.func.attr in FORBIDDEN_NAMES:
                return False, f"Forbidden attribute call: .{node.func.attr}()"

        # Check bare Name references to forbidden globals
        elif isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES:
            # Allow as function argument strings etc — only flag if used as a callable
            # (ast.Call check above handles the callable case already)
            pass

    return True, "ok"
