# dict = {3: 0, 1, 4:2}
class Solution:
    def twoSum(self, nums, target) -> List[int]:
        seen = {}
        for i, x in enumerate(nums):
            diff = target - x
            if diff in seen:
                if seen[diff] != i:
                    return [seen[diff], i]
            seen[x] = i
        return []