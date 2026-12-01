class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        emp={}

        for i in nums:
            if i in emp:
                emp[i]+=1
            else:
                emp[i]=1
            
        l= sorted(emp, key=emp.get, reverse=True)
        return l[:k]