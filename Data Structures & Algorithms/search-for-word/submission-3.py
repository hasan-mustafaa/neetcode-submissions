class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])


        def dfs(r, c, i, path):
            res = False

            #Completion Check
            if i == len(word):
                return True

            #Validity Check
            if (r < 0 or r >= ROWS 
                or c < 0 or c >= COLS
                or (r, c) in path
                or board[r][c] != word[i]):
                    return False

            #Pick, and dfs, if a single is True, res returns true
            path.add((r, c))
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                res = res or dfs(nr, nc, i + 1, path)
            path.discard((r, c))

            return res



        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r, c, 0, set()):
                    return True
        return False
 