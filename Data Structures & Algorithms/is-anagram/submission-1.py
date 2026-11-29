class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash = [0] * 26
        for ele in s:
            hash[ord(ele) - ord('a')]+=1
        for ele in t:
            if hash[ord(ele) - ord('a')] >= 0:
                hash[ord(ele) - ord('a')]-=1
        for ele in hash:
            if ele != 0:
                return False
        return True