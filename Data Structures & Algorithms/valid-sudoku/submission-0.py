class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        placeholder = {}

        # row checking
        print("Row checking:")
        for row in range(len(board)):
            for j in range(len(board[row])):
                if board[row][j] == ".":
                    continue
                if board[row][j] not in placeholder:
                    placeholder[board[row][j]] = 0
                placeholder[board[row][j]] += 1
            print(placeholder.items())
            if any(n > 1 for n in placeholder.values()):
                return False
            placeholder.clear()
        print("\n")
        

        # grid checking
        grid = 0
        print("Grid checking:")
        while grid < 9:
            print(f"Grid {grid}:")
            for row in range(grid, grid+3):
                for j in range(grid, grid+3): # check up to third position + current grid_col
                    if board[row][j] == ".":
                        continue # modify instead the accessing via index??
                    if board[row][j] not in placeholder:
                        placeholder[board[row][j]] = 0
                    placeholder[board[row][j]] += 1
                print(placeholder.items())
                if any(n > 1 for n in placeholder.values()):
                    return False
            grid += 3
            placeholder.clear()
            print("\n")
        print("\n")

        # column checking
        print("Column checking")
        for row in range(len(board)):
            for j in range(len(board[row])):
                if board[j][row] == ".":
                    continue
                if board[j][row] not in placeholder:
                    placeholder[board[j][row]] = 0
                placeholder[board[j][row]] += 1
            print(placeholder.items())
            if any(n > 1 for n in placeholder.values()):
                return False
            placeholder.clear()
        print("\n")
        return True