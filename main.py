import numpy as np
def dna_analyser(dna):
    dna = dna.upper()
    if not dna:
        print("sequence is empty!")
        return


    if not all(base in "ATGC" for base in dna):
        print("Invalid dna sequence!")
        return
    dna_array = np.array(list(dna))

    a = np.count_nonzero(dna_array =="A")
    t = np.count_nonzero(dna_array =="T")
    g = np.count_nonzero(dna_array =="G")
    c = np.count_nonzero(dna_array =="C")
    gc = ((g+c)/dna_array.size)*100
    at = ((a+t)/dna_array.size)*100
    print("dna_length:",dna_array.size)
    print("A:",a)
    print("T:",t)
    print("G:",g)
    print("C:",c)
    print("GC percentage:",gc)
    print("AT percentage:",at)
    return gc
     
dna_analyser("ATGCGCTA")

def compare_dna(dna1,dna2):

    gc1 = dna_analyser(dna1)
    gc2 = dna_analyser(dna2)
    if gc1 > gc2:
        print("DNA 1 has higer GC content")

    elif gc2> gc1:
        print("DNA 2 has higer GC content")

    else :
        print("both sequence have equal gc content")


compare_dna("ATGC","GCGT")



def rna_analyser(rna):
    rna = rna.upper()

    if not rna:
        print("sequence is empty!")
        return
    if not all( base in "AUGC" for base in rna ):
        print("Invalid rna sequence!")
        return
    rna_array=np.array(list(rna))
    a = np.count_nonzero(rna_array == "A")
    u = np.count_nonzero(rna_array == "U")
    g = np.count_nonzero(rna_array == "G")
    c = np.count_nonzero(rna_array == "C")
    gc = ((g+c)/rna_array.size)*100

    print("RNA length:", rna_array.size)
    print("A:",a)
    print("U:",u)
    print("G:",g)
    print("C:",c)
    print("GC percentage:",gc)
    return gc

rna_analyser("AUGCCGA")

def compare_dna_rna(dna, rna):
    dna_gc = dna_analyser(dna)
    rna_gc = rna_analyser(rna)
    if dna_gc is None or rna_gc is None:
        print("cannot compare invalid sequences")
        return

    if dna_gc > rna_gc:
        print("DNA has higher GC content")
    elif rna_gc > dna_gc:
        print("RNA has higher GC content")
    else:
        print("Both have equal GC content") 


print("DNA and RNA Sequence Analyzer")
dna_input = input("Enter DNA sequence:")
rna_input = input("Enter RNA sequence:")

compare_dna_rna(dna_input ,rna_input)
