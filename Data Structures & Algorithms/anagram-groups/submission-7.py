class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        order_to_anagram = {}

        if len(strs) == 1:
            return [strs]

        for word in strs:
            sorted_word = "".join(sorted(word))
            if sorted_word not in order_to_anagram:
                order_to_anagram[sorted_word] = []
            order_to_anagram[sorted_word].append(word)

        return list(order_to_anagram.values())