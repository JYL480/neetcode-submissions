"""


27/12
- can do a l r pointer with a for loop to move aorund....
- Then we have to update the l and r 
- And some i inside

"""


class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        l = 0
        r = len(matrix) - 1

        while l < r:
            for i in range(r - l): # We haev to rotatte at most r - l times ig, after we over then we will move about 

                top, bottom = l, r
                # We are doing tis in reverse
                top_left = matrix[top][l + i]

                matrix[top][l + i] = matrix[bottom - i][l] 

                # Bottom leeft = bpttpm right

                matrix[bottom - i][l] = matrix[bottom][r - i] 

                # bottom right = top right

                matrix[bottom][r - i] = matrix[top + i][r]

                # top right = saved
                matrix[top + i][r] = top_left

            l += 1
            r -= 1

        