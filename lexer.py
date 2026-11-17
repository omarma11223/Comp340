
class Token:
    def __init__(self,type,value):
        self.type = type
        self.value = value


def tokenize(code):
    i = 0
    digit = ""
    tokens = []
    while(i < len(code)):
        if(code[i] == "("):
            tokens.append(Token("LPAREN", code[i]))
        if(code[i].isdigit()):
            digit = ""
            while(i < len(code) and code[i].isdigit()): # added this check to not get an error if the source code ends with digits there be nothing to check to stop this inner while loop.
                digit = digit + code[i]
                i = i + 1
            tokens.append(Token("NUMBER", digit))
        if(code[i] == "+"):
            tokens.append(Token("PLUS", code[i]))
        if(code[i] == "-"):
            tokens.append(Token("MINUS", code[i]))
        if(code[i] == "*"):
            tokens.append(Token("MULTIPLY", code[i]))
        if(code[i] == "/"):
            tokens.append(Token("DIVIDE", code[i]))
        if(code[i] == ")"):
            tokens.append(Token("RPAREN", code[i]))
        i = i + 1

    return tokens
