class Solution:
    def arrayChange(
        self, nums: list[int], operations: list[list[int]]
    ) -> list[int]:
        trans = dict()
        for x, y in reversed(operations):
            trans[x] = trans.get(y, y)

        for i, x in enumerate(nums):
            nums[i] = trans.get(x, x)
        return nums