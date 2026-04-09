from pathlib import Path
import os

from setuptools import setup


ROOT = Path(__file__).resolve().parent


def find_packages_and_dirs():
    packages = ["xtquant"]
    package_dir = {"xtquant": "."}

    for current_root, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in {".git", "__pycache__", ".cursor"}]
        if "__init__.py" not in files:
            continue

        rel = Path(current_root).relative_to(ROOT)
        if str(rel) == ".":
            continue

        rel_posix = rel.as_posix()
        package_name = f"xtquant.{rel_posix.replace('/', '.')}"
        packages.append(package_name)
        package_dir[package_name] = rel_posix

    return packages, package_dir


def collect_package_data():
    package_data = []
    excluded_dirs = {".git", "__pycache__", ".cursor"}
    excluded_suffixes = {".py", ".pyc", ".pyo"}

    for current_root, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in excluded_dirs]
        for filename in files:
            path = Path(current_root) / filename
            rel = path.relative_to(ROOT)
            if rel.name == "setup.py":
                continue
            if rel.suffix in excluded_suffixes:
                continue
            package_data.append(rel.as_posix())

    return sorted(package_data)


def read_readme():
    for candidate in ("README.md", "README.rst", "README.txt"):
        path = ROOT / candidate
        if path.exists():
            return path.read_text(encoding="utf-8")
    return "xtquant Python package"


PACKAGES, PACKAGE_DIR = find_packages_and_dirs()
PACKAGE_DATA = collect_package_data()


setup(
    name="xtquant",
    version="0.1.0",
    description="xtquant Python SDK",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    python_requires=">=3.8",
    packages=PACKAGES,
    package_dir=PACKAGE_DIR,
    include_package_data=True,
    package_data={"xtquant": PACKAGE_DATA},
    install_requires=["requests"],
)
