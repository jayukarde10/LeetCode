class Solution(object):
    def threeSum(self, nums):
        nums.sort()
        ans = []

        for s in range(len(nums)):
            if s > 0 and nums[s] == nums[s-1]:
                continue

            l = s + 1
            r = len(nums) - 1

            while l < r:
                total = nums[s] + nums[l] + nums[r]

                if total == 0:
                    ans.append([nums[s], nums[l], nums[r]])
                    l += 1
                    r -= 1

                    while l < r and nums[l] == nums[l-1]:
                        l += 1

                    while l < r and nums[r] == nums[r+1]:
                        r -= 1

                elif total < 0:
                    l += 1
                else:
                    r -= 1

        return ans