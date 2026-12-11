class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        charset = set()
        substring_length = 0
        l = 0

        for r in range(len(s)):

            while s[r] in charset:
                charset.remove(s[l])
                l+=1

            charset.add(s[r])
            w = r - l+1
            substring_length = max(substring_length,w)
        return substring_length



            
     

    