class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = set()
        largest_substring = 0
        L = 0 

        for R in range(len(s)):

            while s[R] in charSet:
                charSet.remove(s[L])
                L+=1
            
            W = (R - L) + 1
            largest_substring = max(largest_substring, W)
            charSet.add(s[R])

        return  largest_substring
      


    