class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
      
        output = []
        for i in range(len(nums)):
            j = 0
            k = len(nums)-1
            prefix = 1
            postfix = 1
            while j < i:
                prefix *= nums[j]
                j+=1
            while k > i:
                postfix *= nums[k]
                k-=1
            res = prefix * postfix
            
            output.append(res)
        return output
