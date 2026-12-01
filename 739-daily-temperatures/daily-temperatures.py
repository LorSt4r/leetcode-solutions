class Solution(object):
    def dailyTemperatures(self, temperatures):
        stack = []
        answer = [0] * len(temperatures)
        for i,temperature in enumerate(temperatures):
            while stack and temperature > stack[-1][0]:
                stackT, stackIdx = stack.pop()
                answer[stackIdx] = i - stackIdx
            stack.append([temperature,i])
        return answer
            

            


