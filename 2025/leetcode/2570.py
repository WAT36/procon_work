class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        ans=nums1
        nums1id=[nums1[i][0] for i in range(len(nums1))]
        for n2i in nums2:
            if n2i[0] in nums1id:
                ind=nums1id.index(n2i[0])
                ans[ind]=[n2i[0],n2i[1]+ans[ind][1]]
            else:
                ans.append(n2i)
        return sorted(ans)