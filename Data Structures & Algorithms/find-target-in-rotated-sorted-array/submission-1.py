class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        low = 0 
        high = n - 1
        while low < high:
            mid = (low + high) // 2
            if nums[mid] < nums[high]:
                high = mid
            else:
                low = mid + 1
        rotations = low 

        print(rotations)

        lo = 0
        hi = n - 1 
        while lo <= hi:
            mid = (lo + hi) // 2

            j = (mid+rotations) % n
            if nums[j] == target:
                return j

            # print(nums[(lo+rotations) % n])
            # print(nums[(hi+rotations) % n])
            # print(nums[j])
            # print('...')
            
            if target < nums[j]:
                hi = mid - 1
            else:
                lo = mid + 1

        return -1 
