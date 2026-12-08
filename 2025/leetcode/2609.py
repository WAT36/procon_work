class Solution:
    def findTheLongestBalancedSubstring(self, s: str) -> int:
        ans=0
        for i in range(len(s)-1,-1,-1):
            if s[i]=="0" and (i<len(s)-1 and s[i+1]=="1"):
                j=i
                k=i+1
                ansi=1
                while True:
                    j-=1
                    k+=1
                    if j<0 or k>=len(s):
                        break
                    if s[j]=="0" and s[k]=="1":
                        ansi+=1
                    else:
                        break
                ans=max(ans,ansi*2)
        return ans

        
