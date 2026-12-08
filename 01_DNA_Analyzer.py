dna = input("Enter DNA sequence: ").upper()

print("DNA Length:", len(dna))
print("A:", dna.count("A"))
print("T:", dna.count("T"))
print("G:", dna.count("G"))
print("C:", dna.count("C"))

gc = ((dna.count("G") + dna.count("C")) / len(dna)) * 100

print("GC Content:", round(gc, 2), "%")
