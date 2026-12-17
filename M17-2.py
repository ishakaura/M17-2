
from fractions import Fraction

print("PROBABILITY AS A FRACTION")

favourable = int(input("Enter number of favourable outcomes: "))
total = int(input("Enter total number of possible outcomes: "))

if total <= 0 or favourable < 0 or favourable > total:
    print("Invalid input!")
else:
    probability = Fraction(favourable, total)

    print("Probability =", probability)
