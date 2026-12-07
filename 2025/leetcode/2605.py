class Solution:
    def minNumber(self, nums1: list[int], nums2: list[int]) -> int:
        ands=list(set(nums1) & set(nums2))
        if len(ands)>0:
            return min(ands)
        else:
            min1=min(nums1)
            min2=min(nums2)
            return int(str(min([min1,min2])) + str(max([min1,min2])))