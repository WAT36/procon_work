class Solution:
    def splitNum(self, num: int) -> int:
        strnum=str(num)
        ans=99999999999999
        for i in range(1,2**len(strnum) -1):
            bini=bin(i)[2:].zfill(len(strnum))
            #print(bini)
            a=""
            b=""
            for j in range(len(bini)):
                if bini[j]=="0":
                    a=a+strnum[j]
                else:
                    b=b+strnum[j]
            a=''.join(sorted(list(a)))
            b=''.join(sorted(list(b)))
            #print(a,b)
            ans=min(ans,int(a)+int(b))
        return ans