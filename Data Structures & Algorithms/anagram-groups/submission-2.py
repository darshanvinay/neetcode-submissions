class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic={}

        for str in strs:
            sorte= tuple(sorted(str))

            if sorte not in dic:
                dic[sorte]=[]

            dic[sorte].append(str)

        return list(dic.values())


