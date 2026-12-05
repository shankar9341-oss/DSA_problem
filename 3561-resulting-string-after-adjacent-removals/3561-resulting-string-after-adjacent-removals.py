class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for char in s:
            c = ord(char) - ord("a")
            if not stack or ((c + 1) % 26 != stack[-1] and (c - 1) % 26 != stack[-1]):
                stack.append(c)
            else:
                stack.pop()

        return "".join(chr(c + ord("a")) for c in stack)