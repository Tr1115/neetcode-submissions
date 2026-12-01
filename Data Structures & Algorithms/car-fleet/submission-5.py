class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        sorted_pos = sorted((position[i], i) for i in range(len(position)))

        #ith car joins the fleet of the nearest jth car where time[j] >= time[i]
        #monotonically decreasing stack

        stack = []

        for pos, i in sorted_pos:
            time = (target - pos)/ speed[i]

            while stack and stack[-1] <= time:
                stack.pop()
            
            stack.append(time)
        
        return len(stack)
