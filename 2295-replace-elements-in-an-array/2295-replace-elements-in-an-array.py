class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        store={}

        for index, num in enumerate(nums):
            store[num]=index

        for old,new in operations:
            i=store.pop(old)
            nums[i]=new
            store[new]=i

        return nums