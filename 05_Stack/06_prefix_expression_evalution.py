
def prefixEvalution(str):
    stack = []

    for ch in reversed(str):
        if ch.isdigit():
            stack.append(int(ch))
        else:
            left_op = stack.pop()
            right_op = stack.pop()

            if ch == '+':
                result = left_op + right_op
            elif ch == '-':
                result = left_op - right_op
            elif ch == '*':
                result = left_op * right_op
            elif ch == '/':
                result = left_op // right_op
            elif ch == '^':
                result = left_op ** right_op
            else:
                raise ValueError("Invalid operators : ", ch)
            
            stack.append(result)
        
    return stack.pop()

if __name__ == "__main__":
    prefix = "*+53/82"
    result = prefixEvalution(prefix)
    print("Prefix evalution value : ", result)