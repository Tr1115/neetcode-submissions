class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operations = {
            "+": lambda a, b: a + b,
            "-": lambda b, a: b - a,
            "*": lambda a, b: a * b,
            "/": lambda b, a: int(b / a)
        }

        for char in tokens:
            if char in operations:
                a, b = stack.pop(), stack.pop()
                stack.append(operations[char](b, a))
            else:
                stack.append(int(char))
        return int(stack[0])