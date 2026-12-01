class Solution:
    def passThePillow(self, n: int, time: int) -> int:
        dir=1
        now=1
        for i in range(time):
            now=now+dir
            if now==1 or now==n:
                dir*=-1
        return now