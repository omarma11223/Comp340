

code = {
    "baaaaaaaaa": 9,
    "baaaaaaaa": 8,
    "baaaaaaa": 7,
    "baaaaaa": 6,
    "baaaaa": 5,
    "baaaa": 4,
    "milk": "*",
    "mama": "(",
    "dada": ")",
    "baaa": 3,
    "pee": "+",
    "gah": "-",
    "heh": "/",
    "baa": 2,
    "ba": 1,
    "b": 0,
}


def decipher(baby_code):
    lolocode = baby_code  # made a copy of the input string to edit it free. wasn't sure if i could make string subsets with babycode.
    deciphered_code = ""
    while lolocode:
        for word in code:               # so we can check what a string starts with. with starts with. but here we go through every word in our dict.
            if lolocode.startswith(word):           # and check if the word in our dict is at the beginning of our input
                lolocode = lolocode[len(word):]     # if it is then we increment by making a copy of our original string but leaving out the word we found
                deciphered_code += str(code[word])      # we concat the value to our result string.
                break
        else:                       # i was today years old when i learned this else can be made for the loop. what a crazy language.
                lolocode = lolocode[1:]
    return deciphered_code
