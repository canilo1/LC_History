from typing import List

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        LP = 0
        RP = len(numbers) - 1

        while LP < RP:
            current_sum = numbers[LP] + numbers[RP]
            if current_sum > target:
                RP -= 1
            elif current_sum == target:
                return [LP + 1, RP + 1]  # 1-based indexing
            else:
                LP += 1


        