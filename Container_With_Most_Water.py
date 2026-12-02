class Solution:
    def maxArea(self, height: list[int]) -> int:
        
        left         = 0
        right        = len(height) - 1
        largest_area = 0

        while left != right :

            if(height[left] < height[right]) :
                calculated_area = height[left] * (right-left)
                left = left + 1
                
            else :
                calculated_area = height[right] * (right-left)
                right = right - 1 
            
            if(calculated_area > largest_area) :
                largest_area = calculated_area

        return largest_area
        
