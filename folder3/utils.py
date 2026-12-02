def is_even(n: int) -> bool:
    return n % 2 == 0


def reverse_string(text: str) -> str:
    return text[::-1]


if __name__ == "__main__":
    for num in range(1, 6):
        print(f"{num} is even: {is_even(num)}")
    print("Reversed 'python':", reverse_string("python"))
