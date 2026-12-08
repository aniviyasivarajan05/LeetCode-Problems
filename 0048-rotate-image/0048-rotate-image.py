class Solution:
    def rotate(self, mat):
        n = len(mat)

        for i in range(n // 2):
            for j in range(i, n - i - 1):

                temp = mat[i][j]
                mat[i][j] = mat[n - 1 - j][i]
                mat[n - 1 - j][i] = mat[n - 1 - i][n - 1 - j]
                mat[n - 1 - i][n - 1 - j] = mat[j][n - 1 - i]
                mat[j][n - 1 - i] = temp