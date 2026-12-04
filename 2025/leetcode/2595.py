class Solution:
    def evenOddBit(self, n: int) -> list[int]:
        binn=bin(n)[2:][::-1]
        ans=[0,0]
        for i in range(len(binn)):
            if binn[i]=="1":
                if i%2==0:
                    ans[0]=ans[0]+1
                else:
                    ans[1]=ans[1]+1
        return ans