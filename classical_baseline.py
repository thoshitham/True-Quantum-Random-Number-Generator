"""Classical pseudorandom baseline."""
import random

def generate_classical_bits(number_of_bits):
    generator = random.Random()
    return "".join("1" if generator.getrandbits(1) else "0"
                   for _ in range(number_of_bits))
