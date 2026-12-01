def to_binary(num: int) -> str:
    """Binary string of num, viewed as a 32-bit two's complement integer.

    Python ints have unlimited size, so bin(-3) gives '-0b11'.
    Masking with 0xFFFFFFFF shows the actual bit pattern of negative numbers.
    """
    return format(num & 0xFFFFFFFF, "b")
