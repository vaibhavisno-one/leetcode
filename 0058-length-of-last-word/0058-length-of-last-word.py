class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        words=s.strip()
        word=words.split(" ")
        last=word[-1]
        return len(last)
