class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {')': '(', '}': '{', ']': '[' }
        for p in s:
            if p in pairs:
                if not stack:
                    return False
                top = stack.pop()
                if top != pairs[p]:
                    return False
            else:
                stack.append(p)

        return len(stack) == 0
        