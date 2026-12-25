class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        dq = []
        left = 0
        result = []
        
        for i, num in enumerate(nums):
            if left < len(dq) and dq[left] <= i - k:
                left += 1
                
            while len(dq) > left and nums[dq[-1]] <= num:
                dq.pop()
                
            dq.append(i)
            
            if i >= k - 1:
                result.append(nums[dq[left]])
                
        return result
