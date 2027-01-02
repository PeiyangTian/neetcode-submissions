class Solution:
    def rob(self, nums: List[int]) -> int:
        
        return max(nums[0], self.helper(nums[1:]), self.helper(nums[:-1]))
        "跟上一题思路基本一致，只不过这一题增加了一个约束，因为房子是呈圆形排列的，所以头尾不能相连，因此num[1:]的意思是忽略第一个房子取求最大值，num[:-1]的意思是忽略最后一个元素取最大值，num[0]是因为只有一个房子的情况后面两种情况无法覆盖，所以要单独列出来"

    def helper(self, nums):
        rob1, rob2 = 0, 0

        for n in nums:
            newRob = max(rob1 + n, rob2)
            rob1 = rob2
            rob2 = newRob
        return rob2