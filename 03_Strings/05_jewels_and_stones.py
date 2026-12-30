
"""
LeetCode 771 - Jewels and Stones

Problem:
You're given two strings, jewels and stones.
jewels represents the types of stones that are jewels.
stones represents the stones you have.

Return the number of stones that are also jewels.

Letters are case-sensitive. For example, "a" and "A"
are considered different types.

Example 1:
Input: jewels = "aA", stones = "aAAbbbb"
Output: 3

Example 2:
Input: jewels = "z", stones = "ZZ"
Output: 0

Approach:
1. Initialize a counter variable with 0.
2. Iterate through each character in stones.
3. For every stone, iterate through each character in jewels.
4. If both characters match, increment the counter.
5. Return the final count.

Time Complexity: O(n * m)
Space Complexity: O(1)
"""

class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        count = 0

        for i in stones:
            for j in jewels:
                if j == i:
                    count += 1

        return count
