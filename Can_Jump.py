class Solution:
    def canJump(self, nums: list[int]) -> bool:

        lenNums = len(nums)
        
        currentJumps = 0
        for i in range(lenNums):

            # termination condition, we have reached the last element
            if i == lenNums-1:
                return True

            if(i == 0):
                currentJumps = nums[i]
            else:
                currentJumps -= 1
                currentJumps = max(nums[i], currentJumps)
            
            # termination condition, we reached 0 jumps
            if(currentJumps <= 0):
                    return False
                






