# Swap two numbers without using a third variable
# (In everyday Python you would simply write:  a, b = b, a)
def swap_two_numbers(a: int, b: int) -> None:
    print(f"Before swapping: a = {a}, b = {b}")

    # Step 1: XOR both values and store the result in 'a'
    # Now 'a' holds: a ^ b
    a = a ^ b
    print(f"After a = a ^ b => a = {a} (a now holds combined XOR of original a and b)")

    # Step 2: XOR the new 'a' with 'b' to get original 'a' back in 'b'
    # Since a = a ^ b and b = original b
    # So, b = (a ^ b) ^ b = a
    b = a ^ b
    print(f"After b = a ^ b => b = {b} (b now holds original value of a)")

    # Step 3: XOR the new 'a' with new 'b' to get original 'b' back in 'a'
    # So, a = (a ^ b) ^ a = b
    a = a ^ b
    print(f"After a = a ^ b => a = {a} (a now holds original value of b)")

    print(f"After swapping: a = {a}, b = {b}")


"""
a ^ b ^ b = a
a ^ a = 0
0 ^ b = b
"""
