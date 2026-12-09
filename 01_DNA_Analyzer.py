# DNA Sequence Analyzer

dna = input("Enter DNA sequence: ").strip().upper()

# Validate sequence
valid_bases = set("ATGC")

if not dna:
    print("Error: DNA sequence cannot be empty.")

elif not set(dna).issubset(valid_bases):
    print("Error: Invalid DNA sequence. Use only A, T, G and C.")

else:
    # Sequence length
    length = len(dna)

    # Nucleotide count
    a = dna.count("A")
    t = dna.count("T")
    g = dna.count("G")
    c = dna.count("C")

    # GC content
    gc = ((g + c) / length) * 100

    # Display results
    print("\n===== DNA SEQUENCE ANALYSIS =====")
    print("DNA Sequence:", dna)
    print("Sequence Length:", length)

    print("\nNucleotide Composition:")
    print("A:", a)
    print("T:", t)
    print("G:", g)
    print("C:", c)

    print("\nGC Content:", round(gc, 2), "%")
    print("Analysis completed successfully!")
