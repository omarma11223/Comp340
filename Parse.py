PRECEDENCE = {
    '+': 1,
    '-': 1,
    '*': 2,
    '/': 2,
    ')': 0
    
}

class TreeNode:
    def __init__(self,srcToken):
        self.value = srcToken.value
        self.token = srcToken.type
        self.left = None
        self.right = None
        



def parserEX(p , srclist):
        
        if(srclist == None or len(srclist) == 0):
            return None
        if len(srclist) == 1:
            return TreeNode(srclist[0])
        
        
       
        if srclist[0].value == '-':                   # check if a negative is the first token in expression
            leftTree = TreeNode(srclist[0])           # set the negative to the left tree.
            zero = TreeNode(srclist[0])               # making a zero node figured out i have to make it a node first 
            zero.value = '0'                          # and then fill its value and token with the correct values.
            zero.token = 'NUMB'
            srclist[:] = srclist[1:]                 # remove the first token from the list which is op
            negative = parserEX(4, srclist)          #give a high score so we can attach to - negative token
            leftTree.left = zero                     #
            leftTree.right = negative
        elif srclist[0].value == '(' :               # check if the first token is an opening bracket  and avoid it 
            srclist[:] = srclist[1:]                 # remove the first token from the list 
            leftTree = parserEX(0, srclist)          # parse the rest. this is just here to remove brackets pretty much without precedence.
            srclist[:] = srclist[1:]                 # we cut what we used  in the previous line outside of the srclist. we come here after the recursive call. after being at level 1 again whenw see a closing bracket it becomes op and then breaks because it is set to zero
        else:                                        #if the first token is a number we make a tree node for it and move on  outside of the if statment.
            leftTree = TreeNode(srclist[0])          # if number we make a tree node for it and move on  outside of the if statment.

            
        while  len(srclist) > 1 :  # avoiding running out of srclist  since we now delete from it this works.
         
         op = TreeNode(srclist[1])
         
             

        
         cp = PRECEDENCE.get(op.value)  # get the precedence of the operator
        
         if p >= cp :
            break

         
         
        
        
         if p < cp :
            srclist[:] = srclist[2:]  # edit the original list to remove first two tokens
            rightTree = parserEX(PRECEDENCE[op.value],srclist)
            op.left = leftTree
            op.right = rightTree
            leftTree = op            # i want to make the finished tree take the left tree so we can continue building right 
            
            
         
        return leftTree