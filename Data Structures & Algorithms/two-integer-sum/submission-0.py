class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict = {}

        for i in range(len(nums)):
            num = nums[i]
            if target - num in dict:
                return [dict.get(target - num),i]
            dict[ num] = i
        