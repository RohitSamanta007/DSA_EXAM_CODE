def precedence(ch):
    if ch == "^":
        return 3
    elif ch == "/" or ch == "*":
        return 2
    elif ch == "+" or ch == "-":
        return 1
    else:
        return -1

def infixToPostfix(str):
    stack = []
    result = ""

    for ch in str:
        # if the scanned character is an operand, add it to the result string
        if ch.isalnum(): 
            result += ch

        # is the character is "(", then push it to the stack
        elif ch == "(":
            stack.append("(")

        # is the character is ")", then pop the stack element and add the result untill "(" found
        elif ch == ")":
            while stack and stack[-1] != "(":
                result += stack.pop()
            stack.pop() # pop the "(" from the stack
        
        # if character is an operator
        else:
            while stack and precedence(stack[-1]) >= precedence(ch):
                result += stack.pop()
            stack.append(ch) # push the current operator to the stack
    
    # pop all the remaining elements from the stack
    while stack:
        result += stack.pop()
    
    return result

if __name__ == "__main__":
    # input = "(p+q)*(m-n)"
    input = "A+(B*C-D^G)-H"
    print("Infix expression : ", input)
    result = infixToPostfix(input)
    print("Postfix expression : ", result)
