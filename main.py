"""Launcher for Student Grade Management System.

Use this file to choose CLI or GUI mode.
"""

from __future__ import annotations

import sys

from cli_app import run_cli
from gui_app import run_gui


def main() -> None:
    """Run chosen interface mode.

    Usage:
    - python main.py cli
    - python main.py gui
    - python main.py   (interactive mode selection)
    """
    if len(sys.argv) > 1:
        mode = sys.argv[1].strip().lower()
        if mode == "cli":
            run_cli()
            return
        if mode == "gui":
            run_gui()
            return

    print("Select mode:")
    print("1. CLI")
    print("2. GUI")
    choice = input("Enter choice (1/2): ").strip()

    if choice == "1":
        run_cli()
    elif choice == "2":
        run_gui()
    else:
        print("Invalid choice. Use 'python main.py cli' or 'python main.py gui'.")


if __name__ == "__main__":
    main()
