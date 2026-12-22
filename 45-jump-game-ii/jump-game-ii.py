class Solution:
    def jump(self, nums: list[int]) -> int:
        jump=0
        currentEnd = 0
        farthest = 0

        for i in range(len(nums)-1):
            farthest = max(farthest, i + nums[i])

            if i == currentEnd:
                jump += 1
                currentEnd = farthest

        return jump
        