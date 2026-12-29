class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        index_to_number = {}
        compliment = 0 

        for i,n in enumerate(nums):
            compliment = target  - n 

            if compliment in index_to_number:
                return [index_to_number[compliment] , i]

            else:
                index_to_number[n] = i 

        