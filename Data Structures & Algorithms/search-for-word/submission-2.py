class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        w_length = len(word)

        if w_length > rows * cols:
            return False

        visited = set()

        def backtrack(r: int, c: int, idx: int) -> bool:
            if (r, c) in visited or board[r][c] != word[idx]:
                return False

            if idx == w_length - 1:
                return True

            visited.add((r, c))

            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < rows and 0 <= nc < cols:
                    if backtrack(nr, nc, idx + 1):
                        visited.remove((r, c))
                        return True

            visited.remove((r, c))
            return False

        for r in range(rows):
            for c in range(cols):
                if backtrack(r, c, 0):
                    return True

        return False

        # Time: O(rows * cols * 3^L)
        # Space: O(L)
        # L = word length