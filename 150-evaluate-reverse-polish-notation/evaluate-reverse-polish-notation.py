class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        for token in tokens:
            if token not in {"+", "-", "*", "/"}:
                stack.append(int(token))
            elif token == "+":
                first = stack.pop()
                second = stack.pop()
                stack.append(second + first)
            elif token == "-":
                first = stack.pop()
                second = stack.pop()
                stack.append(second - first)
            elif token == "*":
                first = stack.pop()
                second = stack.pop()
                stack.append(second * first)
            elif token == "/":
                first = stack.pop()
                second = stack.pop()
                stack.append(int(second / first))
        return stack[-1]