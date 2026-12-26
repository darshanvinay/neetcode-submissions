class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest=0
        sett= set(nums)

        for i in sett:
            if i-1 not in sett:
                next_num= i+1
                counter=1
                while next_num in sett:
                    counter+=1
                    next_num+=1
                longest=max(counter, longest)
        return longest


