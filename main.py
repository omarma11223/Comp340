#COMP 340 HW5
#Omar Mahmoud
import lexer
import Parse
import evaluator
import printTree

def main():
    srcCode ="1 + 2 * 5+ 15"
    tokSeq = lexer.tokenize(srcCode)
    result = Parse.parserEX(0, tokSeq)
    printTree.printTree(result)


   

if __name__ == "__main__":
    main()
