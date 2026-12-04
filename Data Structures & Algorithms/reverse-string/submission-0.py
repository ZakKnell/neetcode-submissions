class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        backP = len(s) - 1
        frontP = 0

        while frontP < backP:
            s[frontP], s[backP] = s[backP], s[frontP]
            frontP += 1
            backP -= 1