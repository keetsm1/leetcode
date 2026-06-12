#
# @lc app=leetcode id=1 lang=python3
#
# [1] Two Sum
#

# @lc code=start
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        my_dict = {}

        for i in range(len(nums)):
            needed_num = target - nums[i]

            if needed_num in my_dict:
                return [my_dict.get(needed_num), i]
            else:
                my_dict[nums[i]]= i
        
# @lc code=end

