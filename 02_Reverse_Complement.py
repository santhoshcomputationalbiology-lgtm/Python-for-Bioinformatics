dna = input("Enter DNA sequence: ").upper()

complement = ""

for base in dna:
    if base == "A":
        complement += "T"
    elif base == "T":
        complement += "A"
    elif base == "G":
        complement += "C"
    elif base == "C":
        complement += "G"
    else:
        print("Invalid DNA base:", base)
        break
else:
    reverse_complement = complement[::-1]
    print("Original DNA:", dna)
    print("Reverse Complement:", reverse_complement)
