#!/usr/bin/env python3
"""
Main entry point for the Todo Console Application.

This module serves as the entry point for the Phase I implementation.
"""
from todo_app.cli.menu import TodoCLI


def main():
    """Main function to run the Todo Console Application."""
    app = TodoCLI()
    app.run()


if __name__ == "__main__":
    main()