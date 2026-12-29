"""
LeetCode 1108 - Defanging an IP Address

Problem:
Given a valid IPv4 address, return its defanged version.

A defanged IP address replaces every period "." with "[.]".

Example 1:
Input: address = "1.1.1.1"
Output: "1[.]1[.]1[.]1"

Example 2:
Input: address = "255.100.50.0"
Output: "255[.]100[.]50[.]0"

Approach:
1. Initialize an empty string called count.
2. Iterate through each character in the address.
3. If the character is ".", add "[.]" to count.
4. Otherwise, add the original character.
5. Return the final string.

Time Complexity: O(n)
Space Complexity: O(n)
"""

class Solution:
    def defangIPaddr(self, address: str) -> str:
        count = ""

        for i in address:
            if i == ".":
                count = count + "[.]"
            else:
                count += i

        return count