class Solution:
    def rob(self, nums: List[int]) -> int:
        "拆解成子问题求解，求每个子问题的最大值"
        "rob1是到前前一间房子开始，最多能抢多少钱"
        "rob2是到前一间房子开始，最多能抢多少钱"
        
        rob1, rob2 = 0,0

        for n in nums:
            temp = max(n+rob1, rob2)
            rob1 = rob2   #这里让rob1 = rob2 是为了让窗口往前移动，原来的rob1变成rob2的旧值
            rob2 = temp    #这里是update rob2
        return rob2