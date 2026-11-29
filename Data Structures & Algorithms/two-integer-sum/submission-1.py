class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        ans = [0]
        for i in range(len(nums)):
            rem = target - nums[i]
            if rem not in hashmap:
                hashmap[nums[i]] = i
            else:
                ans[0]=hashmap[rem]
                ans.append(i)
                return ans
