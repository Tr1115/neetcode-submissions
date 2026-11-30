class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(position)
        arr = []
        for i in range(n):
            arr.append((position[i], speed[i]))
        
        arr = sorted(arr, reverse = True)
        stack = []
        for i in range(n):
            time = (target - arr[i][0]) / arr[i][1]
            # two cars won't form a fleet if and only if car behind requires a greater time than car ahead
            if not len(stack) or time > (target - stack[-1][0]) / stack[-1][1]:
                stack.append(arr[i])

        return len(stack)