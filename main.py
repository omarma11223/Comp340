#COMP 340 HW5
#Omar Mahmoud
import lexer
import Parse
import evaluator
import printTree

def main():
    srcCode = "poopoo"
    if (srcCode == "poopoo"):
        print("poopoo")
        print("Now it is time to go poo poo")
    else:
        tokSeq = lexer.tokenize(srcCode)
        result = Parse.parserEX(0, tokSeq)
        printTree.printTree(result)
        print()
    
    
        evalResult = evaluator.evaluate(result)
        print("The result is: ", evalResult)
    
   

   

if __name__ == "__main__":
    main()
