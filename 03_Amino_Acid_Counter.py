protein = input("Enter protein sequence: ").upper()

amino_acids = "ACDEFGHIKLMNPQRSTVWY"

print("\nAmino Acid Count:")

for amino_acid in amino_acids:
    count = protein.count(amino_acid)

    if count > 0:
        print(amino_acid, ":", count)

print("\nTotal Amino Acids:", len(protein))
