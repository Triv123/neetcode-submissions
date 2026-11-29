class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash = [0] * 10000
        for ele in nums:
            hash[ele] +=1
        for ele in nums:
            if hash[ele] >1:
                return True
            else:
                continue
        return False