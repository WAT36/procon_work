class Solution:
    def maxDivScore(self, nums: List[int], divisors: List[int]) -> int:
        sc=9999999999
        ans=0
        for i in range(len(divisors)):
            ansi=0
            for j in range(len(nums)):
                if nums[j]%divisors[i]==0:
                    ansi+=1
            #print(i,divisors[i],ans,ansi,sc)
            if ans<ansi:
                ans=ansi
                sc=divisors[i]
            elif ans==ansi:
                if sc>divisors[i]:
                    sc=divisors[i]
        return sc