def greet(name: str = "World") -> str:
    return f"Hello, {name}!"


def farewell(name: str = "World") -> str:
    return f"Goodbye, {name}!"


if __name__ == "__main__":
    print(greet("Python"))
    print(farewell("Python"))
