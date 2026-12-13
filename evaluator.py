

def evaluate(Treenode):
    if Treenode == None:
        return 0
                                                        # what we do here is that we basically call recursion on every node when it is a number
    if Treenode.token == 'NUMB':                        # it returns  so when each expression is complete it evaluates.
        return int(Treenode.value)                      # had to make sure the token is the same one i used in lexer
    if Treenode.value == '+':
        return evaluate(Treenode.left) + evaluate(Treenode.right) # so here we awre supposed to call left and then call right  and then do the operation and return it to any call before it 
    if Treenode.value == '-':
        return evaluate(Treenode.left) - evaluate(Treenode.right)
    if Treenode.value == '*':
        return evaluate(Treenode.left) * evaluate(Treenode.right)
    if Treenode.value == '/':
        return evaluate(Treenode.left) / evaluate(Treenode.right)
    return 0