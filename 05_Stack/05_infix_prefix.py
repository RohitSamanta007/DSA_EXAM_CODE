
def precedence(ch):
    if ch == '^' : return 3
    elif ch == '*' or ch == '/' : return 2
    elif ch == '+' or ch == '-' : return 1
    else : return -1

# without using postfix
# def infixToPrefix(str):
#     stack = []
#     result = ""

#     for ch in reversed(str):
#         if ch.isalnum():
#             result += ch
#         elif ch == ')' :
#             stack.append(ch)
#         elif ch == '(' : 
#             while stack and stack[-1] != ')' : 
#                 result += stack.pop()
#             if stack : stack.pop()
#         else:
#             while stack and precedence(stack[-1]) >= precedence(ch):
#                 result += stack.pop()
#             stack.append(ch)
    
#     while stack:
#         result += stack.pop()

#     return result[::-1]

# using postfix
def infixToPrefix(str):
    # reverse the string
    str = str[::-1]

    # swap '(' to ')' and vice versa
    str = ''.join(')' if c == '(' else '(' if c == ')' else c  for c in str)

    stack = []
    result = ""

    for ch in str:
        if ch.isalnum():
            result += ch
        elif ch == '(':
            stack.append(ch)
        elif ch == ')':
            while stack and stack[-1] != '(':
                result += stack.pop()
            if stack : stack.pop()
        else :
            while stack and precedence(stack[-1]) >= precedence(ch):
                result += stack.pop()
            stack.append(ch)

    while stack:
        result += stack.pop()

    return result[::-1]




if __name__ == "__main__":
    # input = "(p+q)*(m-n)"
    input = "A+(B*C-D^G)-H"
    print("Infix expression : ", input)
    result = infixToPrefix(input)
    print("Prefix expression : ", result)