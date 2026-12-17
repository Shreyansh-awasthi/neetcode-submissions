class Solution:
    def maxArea(self, heights: list[int]) -> int:
        left = 0
        right = len(heights) - 1
        max_area = 0

        while left < right:
            width = right - left
            if heights[left] < heights[right]:
                area = width * heights[left]
                left += 1
            else:
                area = width * heights[right]
                right -= 1

            if area > max_area:
                max_area = area

        return max_area
