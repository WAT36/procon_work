class Solution:
    def vowelStrings(self, words: list[str], left: int, right: int) -> int:
        ans=0
        vowel=["a","e","i","o","u"]
        for i in range(left,right+1):
            if words[i][0] in vowel and words[i][-1] in vowel:
                ans+=1
                #print(i,words[i])
        return ans