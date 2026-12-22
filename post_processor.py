"""Classical post-processing and QRNG utility functions."""
import secrets

def von_neumann_extractor(bits):
    """Map 01 -> 0 and 10 -> 1; discard 00 and 11."""
    output = []
    for i in range(0, len(bits) - 1, 2):
        pair = bits[i:i + 2]
        if pair == "01":
            output.append("0")
        elif pair == "10":
            output.append("1")
    return "".join(output)

def random_integer(bits, lower, upper):
    """Extract an unbiased integer in [lower, upper] using rejection sampling."""
    if lower > upper:
        raise ValueError("lower must be <= upper")
    width = upper - lower + 1
    bit_width = max(1, (width - 1).bit_length())
    limit = (1 << bit_width) // width * width
    usable = bits[:]
    index = 0
    while True:
        if index + bit_width > len(usable):
            # This is only a convenience fallback for the demo; secrets is used
            # to avoid returning a biased result when the supplied stream runs out.
            candidate = secrets.randbelow(limit)
        else:
            candidate = int(usable[index:index + bit_width], 2)
            index += bit_width
        if candidate < limit:
            return lower + (candidate % width)

def generate_hex_key(bits, length_bits=128):
    """Convert a bitstream to a hex string; requires enough input bits."""
    if length_bits <= 0 or length_bits % 4 != 0:
        raise ValueError("length_bits must be a positive multiple of 4")
    if len(bits) < length_bits:
        raise ValueError(f"Need {length_bits} bits, but received {len(bits)}.")
    return f"{int(bits[:length_bits], 2):0{length_bits // 4}x}"
