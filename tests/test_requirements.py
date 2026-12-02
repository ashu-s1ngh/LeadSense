import ast
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _normalize_package_name(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def test_requirements_lists_every_direct_app_import():
    requirements = {
        _normalize_package_name(match.group(1))
        for line in (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines()
        if (match := re.match(r"\s*([A-Za-z0-9_.-]+)\s*(?:\[.*\])?\s*==", line))
    }

    imports = set()
    for path in (ROOT / "app").rglob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imports.update(alias.name.split(".", 1)[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                imports.add(node.module.split(".", 1)[0])

    external_imports = imports - sys.stdlib_module_names - {"app"}
    missing = {
        module
        for module in external_imports
        if _normalize_package_name(module) not in requirements
    }
    assert not missing, f"Direct app imports missing from requirements.txt: {sorted(missing)}"
