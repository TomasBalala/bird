def birdify(text):
    sam = "aeiouy"
    vysl = ""

    for ch in text:
        if ch == " ":
            vysl += " "
        elif ch in sam:
            vysl += ch * 3
        else:
            vysl += ch + ch
    return vysl



print(birdify("how you doin"))