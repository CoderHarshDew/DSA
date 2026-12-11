class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        curr_row = dict()
        curr_col = dict()
        curr_box = dict()

        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] in curr_row:
                    if board[i][j] != '.':
                        return False
                curr_row[board[i][j]] = 0

                if board[j][i] in curr_col:
                    if board[j][i] != '.':
                        return False
                curr_col[board[j][i]] = 0
                temp = board[i + (j // 3) - i % 3][j - 3 * (j // 3) + 3 * (i % 3)]
                if temp in curr_box:
                    if temp != '.':
                        return False
                curr_box[temp] = 0
            curr_row = dict()
            curr_col = dict()
            curr_box = dict()

        return True

# Approach, loop through the whole board once. For each element check if it already exists
# in current row, column or box, if yes return False, use dict to make the lookup O(1)
# then as the loop runs only once over the board, if board size is n
# time complexity becomes O(n)

# To scan box k (0 to 8), cell c (0 to 8) inside it:
#
# k picks the box, and its top-left corner is row = 3 * (k // 3), col = 3 * (k % 3).
# c picks the cell inside the box, and its offset is + c // 3 for the row and + c % 3 for the column.
# Final formula: row = 3 * (k // 3) + c // 3 and col = 3 * (k % 3) + c % 3
#
# Rule of thumb: for each axis, one index selects the block (multiply by 3), the other selects the position inside it (no multiply). // goes to the row and % goes to the column, for both.
#
# Sanity checks before running:
#
# k=0, c=0 gives (0, 0)
# k=1, c=0 gives (0, 3)
# k=3, c=0 gives (3, 0)
# k=8, c=8 gives (8, 8)
#
# Bug symptoms:
#
# Stuck in the first box: the corner part is missing, or it uses a constant instead of k.
# Right box shape but wrong place (like your i=1..3, j=0..2): the corner offset is on the wrong axis, or // and % are swapped.
#
# Shortcut: if you don't need box-by-box order, skip all of this and key by (i // 3, j // 3) while scanning row by row.


