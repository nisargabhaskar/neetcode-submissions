class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        zeroCount = 0
        for n in nums:
            if n == 0 :
                zeroCount += 1
                if zeroCount == 2:
                    return [0] * len(nums)
            else :
                prod = prod * n
        res = [0] * len(nums)
        if zeroCount == 1:
            for i in range(len(nums)):
                if nums[i] == 0:
                    res[i] = prod
        else:
            for i in range(len(nums)):
                res[i] = prod // nums[i]
        return res 