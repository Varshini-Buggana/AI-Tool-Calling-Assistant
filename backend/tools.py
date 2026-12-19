from langchain_core.tools import tool

@tool
def multiply_numbers(a: int, b: int):
    """Multiply two numbers and return the result."""  # this is docstring - Describes what the tool does.
    return a * b

@tool
def add_numbers(a: int, b: int):
    """Add two numbers and return the result."""
    return a + b