def is_even(n: int) -> bool:
    return n % 2 == 0


if __name__ == "__main__":
    for num in range(1, 6):
        print(f"{num} is even: {is_even(num)}")
