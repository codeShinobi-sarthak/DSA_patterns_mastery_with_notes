from bit_manipulation.fundamental_tricks.binary_utils import to_binary


# Check if the number is odd or even
def check_odd_even(num: int) -> None:
    # Display the binary representation of the number for better understanding
    print(f"Binary representation of {num} : {to_binary(num)}")

    # The bitwise AND operation with 1 checks the least significant bit (LSB)
    result = num & 1  # Perform bitwise AND with 1
    print(f"Result of (num & 1): {result}")  # Show the result of the AND operation

    if result == 1:
        # If the result is 1, the number is odd
        print("Number is Odd")
    else:
        # If the result is 0, the number is even
        print("Number is Even")
