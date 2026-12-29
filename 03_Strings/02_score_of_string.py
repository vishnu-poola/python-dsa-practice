"""
LeetCode 3110 - Score of a String

Problem:
You are given a string s. The score of the string is
the sum of the absolute differences between the ASCII
values of adjacent characters.

Example:
Input: s = "hello"
Output: 13

Explanation:
|h - e| + |e - l| + |l - l| + |l - o|
= 3 + 7 + 0 + 3
= 13
"""


s = "hello"
m = len(s)
n = 0

for i in range(m - 1):
    a = abs(ord(s[i]) - ord(s[i + 1]))
    n += a

print(n)