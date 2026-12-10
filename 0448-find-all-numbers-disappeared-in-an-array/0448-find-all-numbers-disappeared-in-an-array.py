class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        s=set(nums)

        total=len(nums)+1
        arr=[]

        for i in range(1,total):
            if i not in s:
                arr.append(i)

        return arr
