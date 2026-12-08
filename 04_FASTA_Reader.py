filename = input("Enter FASTA file name: ")

try:
    with open(filename, "r") as file:
        sequence = ""

        for line in file:
            if not line.startswith(">"):
                sequence += line.strip()

    print("FASTA Sequence:", sequence)
    print("Sequence Length:", len(sequence))

except FileNotFoundError:
    print("File not found. Please check the file name.")
