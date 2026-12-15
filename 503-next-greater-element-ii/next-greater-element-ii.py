class Solution:
    #Solved by Jehad Hasan
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = [-1] * n
        stack = []

        for i in range(2 * n):
            current = i % n

            while stack and nums[current] > nums[stack[-1]]:
                j = stack.pop()
                result[j] = nums[current]

            if i < n:
                stack.append(current)

        return result