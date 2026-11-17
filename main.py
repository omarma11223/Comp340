#COMP 340 HW5
#Omar Mahmoud
import lexer
def main():
    srcCode ="((12+3*5)+5/4)"
    tokSeq = lexer.tokenize(srcCode)



    for i in tokSeq:
       print(i.type, i.value)

if __name__ == "__main__":
    main()
