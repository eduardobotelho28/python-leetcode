class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        rotate_map = {}
        for index, num in enumerate(nums):

            new_index = (index + k) % len(nums)

            rotate_map[new_index] = num 

        for i in range(len(nums)):
            nums[i] = rotate_map[i] 
