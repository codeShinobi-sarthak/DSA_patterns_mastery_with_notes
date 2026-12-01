from bit_manipulation.fundamental_tricks.binary_utils import to_binary


# Method 1: Divide by power of 2 using right shift
def divide_by_power_of_two(num: int, k: int) -> None:
    print(f"Original number: {num} (Binary: {to_binary(num)})")
    print(f"We want to divide it by 2^{k} i.e., {1 << k}")

    # Right shift divides the number by 2^k
    result = num >> k

    print(f"After shifting right by {k} bits:")
    print(f"Result in binary: {to_binary(result)}")
    print(f"Final Result: {result}")


# Method 2: Divide two numbers without using '/' (bit logic version of long division)
def divide_two_numbers(dividend: int, divisor: int) -> None:
    print(f"\nDividing {dividend} by {divisor} using bit logic")

    if divisor == 0:
        print("Error: Division by zero is undefined!")
        return

    # Display the original number in binary
    print(f"Original number ({dividend}) in binary: {to_binary(dividend)}")
    print(f"Original number ({divisor}) in binary: {to_binary(divisor)}")

    negative = (dividend < 0) ^ (divisor < 0)  # XOR to check if signs differ

    # Work with positive values (Python ints never overflow while shifting)
    a = abs(dividend)
    b = abs(divisor)
    result = 0

    # Long division via shifting
    for i in range(31, -1, -1):
        if (a >> i) >= b:
            result += 1 << i
            a -= b << i

    result = -result if negative else result
    print(f"Final Quotient: {result}")
