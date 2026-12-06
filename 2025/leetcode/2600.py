class Solution:
    def kItemsWithMaximumSum(self, numOnes: int, numZeros: int, numNegOnes: int, k: int) -> int:
        ans=0
        if k<=numOnes:
            ans+=k
            return ans
        else:
            ans+=numOnes
            k-=numOnes

        if k<=numZeros:
            return ans
        else:
            k-=numZeros

        if k<=numNegOnes:
            ans-=k
            return ans
        else:
            ans-=numNegOnes
            k-=numNegOnes