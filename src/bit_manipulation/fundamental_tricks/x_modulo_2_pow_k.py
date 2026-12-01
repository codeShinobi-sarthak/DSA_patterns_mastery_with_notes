from bit_manipulation.fundamental_tricks.binary_utils import to_binary


# Computes num % (2^k) using bitwise operations
def x_modulo(num: int, k: int) -> None:
    # Print the original number and its binary form
    print(f"Original number: {num} (Binary: {to_binary(num)})")
    print(f"We want to compute num % (2^{k})")

    # Step 1: Calculate 2^k using left shift
    # Left shifting 1 by k bits gives us 2 raised to the power k
    # For example, 1 << 3 = 8 (i.e., 2^3)
    power_of_two = 1 << k
    print(f"2^{k} = {power_of_two} (Binary: {to_binary(power_of_two)})")

    # Step 2: Subtract 1 from 2^k to get a bitmask where the lowest k bits are 1
    # Example: if k = 3 → 2^k = 8 → mask = 7 → Binary: 00000111
    # This mask helps isolate the lowest k bits of the number
    mask = power_of_two - 1
    print(f"Mask (2^k - 1): {mask} (Binary: {to_binary(mask)})")

    # Step 3: Perform bitwise AND between the number and the mask
    # Why? Because only the lowest k bits will remain — rest will be 0
    # This gives us exactly what we want: num % 2^k
    result = num & mask

    # Output the result with binary clarity (zfill pads with zeros up to width 8)
    print(f"Binary of num    : {to_binary(num).zfill(8)}")
    print(f"Binary of mask   : {to_binary(mask).zfill(8)}")
    print(f"AND Result       : {to_binary(result).zfill(8)}")
    print(f"So, {num} % {power_of_two} = {result}")


"""
num = 77              → Binary: 1001101
k = 3                 → So 2^3 = 8
Mask = 8 - 1 = 7      → Binary: 0000111

Now:  77 & 7

              1001101 (77)
            & 0000111  (7)
            ---------
              0000101 → 5 ✅

So, 77 % 8 = 5
"""
