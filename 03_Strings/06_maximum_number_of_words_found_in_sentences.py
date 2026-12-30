
"""
LeetCode 2114 - Maximum Number of Words Found in Sentences

Problem:
You are given an array of strings called sentences.
Each string represents a sentence.

Return the maximum number of words found in any single sentence.

Example 1:
Input: sentences = [
    "alice and bob love leetcode",
    "i think so too",
    "this is great thanks very much"
]
Output: 6

Explanation:
The first sentence contains 5 words.
The second sentence contains 4 words.
The third sentence contains 6 words.
Therefore, the maximum number of words is 6.

Example 2:
Input: sentences = ["please wait", "continue to fight", "continue to win"]
Output: 3

Approach:
1. Initialize count with 0.
2. Iterate through each sentence.
3. Use split() to separate the sentence into words.
4. Use len() to count the words.
5. Use max() to keep track of the maximum word count.
6. Return the final maximum count.

Time Complexity: O(total characters across all sentences)
Space Complexity: O(maximum sentence length)
"""

class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        count = 0

        for i in sentences:
            words = i.split()
            count = max(len(words), count)

        return count
