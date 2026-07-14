
def evalutePostfix(str):
    stack =[]

    for ch in str:
        # print(ch)
        if ch.isdigit():
            stack.append(int(ch))
            print(ch)
        else:
            num2 = stack.pop()
            num1 = stack.pop()

            if ch == '+':
                result = num1 + num2
            elif ch == '-':
                result = num1 - num2
            elif ch == '*':
                result = num1 * num2
            elif ch == '/':
                result = num1 // num2
            elif ch == '^':
                result = num1 ** num2
            else:
                raise ValueError("Unsupported operator : ", ch)
            
            stack.append(result)
    
    return stack.pop()


if __name__ == "__main__":
    postfix = "53+82/*"
    result = evalutePostfix(postfix)
    print("The value of postfix evalution is : ", result)