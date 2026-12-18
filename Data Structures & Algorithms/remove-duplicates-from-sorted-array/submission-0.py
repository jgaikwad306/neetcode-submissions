class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        stack = []
        for num in nums:
            if stack and (stack[-1] == num):
                pass
            else:
                stack.append(num)
        nums[:] = stack
        length = len(stack)
        return length
        