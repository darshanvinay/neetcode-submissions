class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l=0
        chars=set()
        count=0
        for i in range(len(s)):
            while s[i] in chars:
                chars.remove(s[l])
                l+=1
            
            chars.add(s[i])
            count=max(count,i-l+1)

        return count


