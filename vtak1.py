def translation(retazec):
    sam = "aeiouy"
    i = 0
    vysledok = ""

    while i < len(retazec):
        znak = retazec[i]
        vysledok += znak

        if znak in sam:
            i += 3
        else:
            i += 2

    return vysledok


print(translation("hieeelalaooo"))