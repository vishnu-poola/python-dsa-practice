
"""
LeetCode 2011 - Final Value of Variable After Performing Operations

Difficulty: Easy
Topic: Array, String

Problem Statement:
There is a programming language with only four operations
and one variable X.

1. ++X and X++ increment X by 1.
2. --X and X-- decrement X by 1.

Initially, X = 0.

Given an array of strings called operations, return the
final value of X after performing all operations.

Example 1:
Input:
operations = ["--X", "X++", "X++"]

Output:
1

Explanation:
Initially, X = 0
--X  -> X = -1
X++  -> X = 0
X++  -> X = 1

Example 2:
Input:
operations = ["++X", "++X", "X++"]

Output:
3

Approach:
1. Initialize X with 0.
2. Iterate through every operation in the list.
3. If the operation is "++X" or "X++", increment X.
4. Otherwise, decrement X.
5. Return the final value of X.

Python Solution:
"""

class Solution:
    def finalValueAfterOperations(self, operations: list[str]) -> int:
        x = 0

        for i in operations:
            if i == "++X" or i == "X++":
                x += 1
            else:
                x -= 1

        return x


"""
Complexity Analysis:

Time Complexity: O(n)
Each operation is processed exactly once.

Space Complexity: O(1)
Only one extra variable X is used.
"""
