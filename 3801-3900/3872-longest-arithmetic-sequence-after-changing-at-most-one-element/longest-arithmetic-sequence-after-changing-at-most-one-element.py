class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        diffs = [b-a for a,b in pairwise(nums)]

        longest = [1]*(n-1)
        for i in range(n-3,-1,-1):
            if diffs[i] == diffs[i+1]:
                longest[i] = longest[i+1] + 1
        print(diffs)
        print(longest)

        ans = 1
        for i in range(n-1):
            l = longest[i]
            ans = max(ans, l + 2)
            if i+l+2 < n and 2*diffs[i] == diffs[i+l] + diffs[i+l+1]:
                if i+l+3 < n and diffs[i+l+2] == diffs[i]:
                    ans = max(ans, l+3 + longest[i+l+2])
                else:
                    ans = max(ans, l+2 + longest[i+l+1])
            if i+2 < n-1 and diffs[i] + diffs[i+1] == 2*diffs[i+2]:
                ans = max(ans, 3 + longest[i+2])

        return min(ans, n)

    def longestArithmetic2(self, nums: List[int]) -> int:
        n = len(nums)
        pre = [[1, 0] for _ in range(n)]
        ans = 1

        for i in range(1, n):
            d = nums[i] - nums[i - 1]

            if pre[i - 1][1] == d:
                pre[i] = [pre[i - 1][0] + 1, d]
            else:
                pre[i] = [2, d]

            ans = max(ans, pre[i][0])

        if ans == n:
            return n


        ans += 1

        suf = [[1, 0] for _ in range(n)]

        for i in range(n - 2, -1, -1):
            d = nums[i + 1] - nums[i]

            if suf[i + 1][1] == d:
                suf[i] = [suf[i + 1][0] + 1, d]
            else:
                suf[i] = [2, d]

        for i in range(1, n - 1):
            d = nums[i + 1] - nums[i - 1]

            if d % 2 != 0:
                continue

            diff = d // 2

            # Case 1: Append two elements to the left arithmetic subarray
            if pre[i - 1][1] == diff:
                ans = max(ans, pre[i - 1][0] + 2)

            # Case 2: Prepend two elements to the right arithmetic subarray
            if suf[i + 1][1] == diff:
                ans = max(ans, suf[i + 1][0] + 2)

            # Case 3: Connect the arithmetic subarrays on both sides
            if pre[i - 1][1] == diff and suf[i + 1][1] == diff:
                ans = max(ans, pre[i - 1][0] + suf[i + 1][0] + 1)

        return ans