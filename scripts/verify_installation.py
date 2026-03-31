#!/usr/bin/env python3
"""
Verify that the project installation is correct.

This script checks:
- Python version
- Required packages are installed
- Data files exist
- Module imports work correctly
"""

import sys
from pathlib import Path

# Color codes for terminal output
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"


def print_success(msg):
    """Print success message in green."""
    print(f"{GREEN}✓{RESET} {msg}")


def print_error(msg):
    """Print error message in red."""
    print(f"{RED}✗{RESET} {msg}")


def print_warning(msg):
    """Print warning message in yellow."""
    print(f"{YELLOW}⚠{RESET} {msg}")


def check_python_version():
    """Check Python version is 3.8+."""
    version = sys.version_info
    if version.major == 3 and version.minor >= 8:
        print_success(f"Python version: {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print_error(f"Python version {version.major}.{version.minor} is too old. Requires 3.8+")
        return False


def check_package(package_name, import_name=None):
    """Check if a package is installed."""
    import_name = import_name or package_name
    try:
        __import__(import_name)
        print_success(f"Package installed: {package_name}")
        return True
    except ImportError:
        print_error(f"Package missing: {package_name}")
        return False


def check_file(filepath, description):
    """Check if a file exists."""
    path = Path(filepath)
    if path.exists():
        size = path.stat().st_size
        if size > 0:
            print_success(f"{description}: {filepath} ({size:,} bytes)")
            return True
        else:
            print_warning(f"{description}: {filepath} (empty file)")
            return False
    else:
        print_error(f"{description}: {filepath} (not found)")
        return False


def check_module_import(module_path, description):
    """Check if a custom module can be imported."""
    try:
        __import__(module_path)
        print_success(f"Module imports: {description}")
        return True
    except ImportError as e:
        print_error(f"Module import failed: {description} - {e}")
        return False


def main():
    """Run all verification checks."""
    print("=" * 60)
    print("Energy Self-Consumption Analysis - Installation Verification")
    print("=" * 60)
    print()

    all_checks_passed = True

    # Check Python version
    print("[1/4] Checking Python version...")
    if not check_python_version():
        all_checks_passed = False
    print()

    # Check required packages
    print("[2/4] Checking required packages...")
    required_packages = [
        ("pandas", "pandas"),
        ("numpy", "numpy"),
        ("plotly", "plotly"),
        ("yaml", "yaml"),
        ("jupyter", "jupyter"),
        ("ipywidgets", "ipywidgets"),
    ]

    for package_name, import_name in required_packages:
        if not check_package(package_name, import_name):
            all_checks_passed = False
    print()

    # Check project modules
    print("[3/4] Checking project modules...")
    modules = [
        ("src.data_loader", "Data Loader"),
        ("src.logging_config", "Logging Config"),
    ]

    # Add src to path for imports
    project_root = Path(__file__).parent.parent
    sys.path.insert(0, str(project_root))

    for module_path, description in modules:
        if not check_module_import(module_path, description):
            all_checks_passed = False
    print()

    # Check data files
    print("[4/4] Checking data files...")
    data_files = [
        ("data/raw/generation.json", "Generation data (PVGIS)"),
        ("data/raw/consumption.csv", "Consumption data"),
    ]

    for filepath, description in data_files:
        full_path = project_root / filepath
        if not check_file(full_path, description):
            all_checks_passed = False
    print()

    # Summary
    print("=" * 60)
    if all_checks_passed:
        print_success("All checks passed! Installation is correct.")
        print()
        print("Next steps:")
        print("  1. Run example: uv run python examples/analyze_energy_balance.py")
        print("  2. Start Jupyter: uv run jupyter notebook")
        print("  3. Read docs: docs/data-loader-guide.md")
    else:
        print_error("Some checks failed. Please fix the issues above.")
        print()
        print("Common solutions:")
        print("  - Install dependencies: uv sync")
        print("  - Check data files exist in data/raw/")
        print("  - Verify Python version: python --version")
        return 1
    print("=" * 60)

    return 0


if __name__ == "__main__":
    sys.exit(main())
