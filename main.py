#COMP 340 Final
#Omar Mahmoud
import lexer
import Parse
import evaluator
import printTree
import Decipher
def main():
    print("\n Hello baby language.\n Enter baby exp and see what you get.")
    while True:
     babyExp = input(">>>")
     if babyExp == "poopoo":
            break     
     srcCode = Decipher.decipher(babyExp)
     print("The deciphered code is: ", srcCode)
     srcList = lexer.tokenize(srcCode)
     rootNode = Parse.parserEX(0, srcList)
     result = evaluator.evaluate(rootNode)
     print("The result is: ", result)
    
print("Now it is time to go poo poo.")

   

if __name__ == "__main__":
    main()
