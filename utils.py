def gc_content(sequence):
    sequence = sequence.upper()
    gc_count = sequence.count("G") + sequence.count("C")
    return (gc_count / len(sequence)) * 100 if sequence else 0


def reverse_complement(sequence):
    complement = str.maketrans("ATCG", "TAGC")
    return sequence.upper().translate(complement)[::-1]
