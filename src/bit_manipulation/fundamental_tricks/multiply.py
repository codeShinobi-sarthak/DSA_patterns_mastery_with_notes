from bit_manipulation.fundamental_tricks.binary_utils import to_binary


# Multiply a number by 2^k using bitwise shift
def multiply_by_power_of_two(num: int, k: int) -> None:
    # Step 1: Display the original number
    print(f"Original number: {num} (Binary: {to_binary(num)})")
    print(f"We want to multiply it by 2^{k} i.e., {1 << k}")

    # Step 2: Use left shift operator
    # Left shifting a number by k positions means: num * 2^k
    result = num << k

    # Step 3: Binary Explanation
    print(f"After shifting 'num' left by {k} bits")
    print(f"Result in binary: {to_binary(result)}")
    print(f"Final Result: {result}")


# BONUS: Multiply any two numbers without using * operator (pure bit logic)
def multiply_two_numbers(a: int, b: int) -> None:
    print(f"Multiplying {a} and {b} using bit logic (Russian Peasant Method)")

    # Display the original number in binary
    print(f"Original number ({a}) in binary: {to_binary(a)}")
    print(f"Original number ({b}) in binary: {to_binary(b)}")

    result = 0

    while b > 0:
        # If last bit of b is 1, add current a to result
        if (b & 1) == 1:
            print(f"Adding {a} to result (as b's LSB is 1)")
            result += a

        # Double 'a' and halve 'b'
        a <<= 1  # a = a * 2
        b >>= 1  # b = b // 2

    print(f"Final Result: {result}")
