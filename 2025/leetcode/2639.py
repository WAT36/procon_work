class Solution:
    def findColumnWidth(self, grid: list[list[int]]) -> list[int]:
        ans=[0 for _ in range(len(grid[0]))]
        for i in range(len(grid)):
            ansi=[len(str(grid[i][j])) for j in range(len(grid[i]))]
            ans=[max(ans[j],ansi[j]) for j in range(len(ans))]
        return ans