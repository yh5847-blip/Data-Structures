def count_connected(voxel_grid):
    # TODO: Please write your code here
    cnt=0
    def dfs(grid,i,j,k):
        if i<0 or i>=len(grid) or j<0 or j>=len(grid[0]) or k<0 or k>=len(grid[0][0]):
            return
        if grid[i][j][k] == 0 or grid[i][j][k]==2:
            return

        grid[i][j][k]=2
        directions=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
        for di,dj,dk in directions:
            dfs(grid,i+di,j+dj,k+dk)
    for i in range(len(voxel_grid)):
        for j in range(len(voxel_grid[0])):
            for k in range(len(voxel_grid[0][0])):
                if voxel_grid[i][j][k] ==1:
                    cnt+=1
                    dfs(voxel_grid,i,j,k)
    return cnt




def visualise(voxel_grid):
    """
    This is a given method for visualising a provided voxel-grid.
    You can not change this function.
    """
    import numpy as np
    import matplotlib.pyplot as plt

    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    ax.voxels(np.array(voxel_grid))
    plt.show()


def main():
    # multidimensional representation of a single voxel.
    single_cube = [
        [
            [1]
        ]
    ]
    # Uncomment the following line of code to visualise the 3d-array using matplotlib.
    # You need to comment this line when submitting your solution to gradescope to prevent errors.
    # visualise(single_cube)
    print(count_connected(single_cube))  # Should print the integer "1"

    # multidimensional representation of two cube-like components.
    two_cube_like_components = [
        [
            [1, 1, 0, 0, 0],
            [1, 1, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0]
        ], [
            [1, 1, 0, 0, 0],
            [1, 1, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0]
        ], [
            [1, 0, 0, 0, 0],
            [1, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 1],
            [0, 0, 0, 0, 1]
        ], [
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 1, 1],
            [0, 0, 0, 1, 1]
        ], [
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 1, 1],
            [0, 0, 0, 1, 1]
        ]
    ]
    # Uncomment the following line of code to visualise the 3d-array using matplotlib.
    # You need to comment this line when submitting your solution to gradescope to prevent errors.
    # visualise(two_cube_like_components)
    print(count_connected(two_cube_like_components))  # Should print the integer "2"

    # multidimensional representation of 6 bars in diagonal.
    six_bars = [
        [
            [1, 0, 0, 0, 0, 0],
            [0, 1, 0, 0, 0, 0],
            [0, 0, 1, 0, 0, 0],
            [0, 0, 0, 1, 0, 0],
            [0, 0, 0, 0, 1, 0],
            [0, 0, 0, 0, 0, 1]
        ],
        [
            [0, 0, 0, 0, 0, 0],
            [0, 1, 0, 0, 0, 0],
            [0, 0, 1, 0, 0, 0],
            [0, 0, 0, 1, 0, 0],
            [0, 0, 0, 0, 1, 0],
            [0, 0, 0, 0, 0, 1]
        ],
        [
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 1, 0, 0, 0],
            [0, 0, 0, 1, 0, 0],
            [0, 0, 0, 0, 1, 0],
            [0, 0, 0, 0, 0, 1]
        ],
        [
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 1, 0, 0],
            [0, 0, 0, 0, 1, 0],
            [0, 0, 0, 0, 0, 1]
        ],
        [
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 1, 0],
            [0, 0, 0, 0, 0, 1]
        ],
        [
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 1]
        ]
    ]
    # Uncomment the following line of code to visualise the 3d-array using matplotlib.
    # You need to comment this line when submitting your solution to gradescope to prevent errors.
    # visualise(six_bars)
    print(count_connected(six_bars))  # Should print the integer "6"

    # multidimensional representation of 3 connected blocks.
    connected_blocks = [
        [
            [1, 1, 0, 0],
            [1, 1, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0],
        ],
        [
            [0, 0, 0, 0],
            [0, 1, 1, 0],
            [0, 1, 1, 0],
            [0, 0, 0, 0],
        ],
        [
            [0, 0, 0, 0],
            [0, 1, 1, 0],
            [0, 1, 1, 0],
            [0, 0, 0, 0],
        ],
        [
            [0, 0, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 1, 1],
            [0, 0, 1, 1],
        ]
    ]
    # Uncomment the following line of code to visualise the 3d-array using matplotlib.
    # You need to comment this line when submitting your solution to gradescope to prevent errors.
    # visualise(connected_blocks)
    print(count_connected(connected_blocks))  # Should print the integer "1"

    # multidimensional representation of 2 bars.
    two_bars = [
        [
            [1, 0],
        ], [
            [0, 1],
        ]
    ]
    # Uncomment the following line of code to visualise the 3d-array using matplotlib.
    # You need to comment this line when submitting your solution to gradescope to prevent errors.
    # visualise(two_bars)
    print(count_connected(two_bars))  # Should print the integer "2"

    # multidimensional representation of 2 bars (2).
    two_bars_2 = [
        [
            [1, 0, 0],
            [1, 0, 0],
            [1, 0, 0],
        ], [
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0],
        ], [
            [0, 0, 0],
            [0, 0, 0],
            [1, 1, 1],
        ]
    ]
    # Uncomment the following line of code to visualise the 3d-array using matplotlib.
    # You need to comment this line when submitting your solution to gradescope to prevent errors.
    # visualise(two_bars_2)
    print(count_connected(two_bars_2))  # Should print the integer "2"

    # multidimensional representation of 3 connected componentes.
    connected_3 = [
        [
            [1, 0, 0],
            [1, 0, 0],
            [1, 0, 0],
        ], [
            [1, 0, 0],
            [0, 1, 0],
            [0, 0, 1],
        ], [
            [0, 0, 0],
            [0, 0, 0],
            [1, 1, 1],
        ]
    ]
    # Uncomment the following line of code to visualise the 3d-array using matplotlib.
    # You need to comment this line when submitting your solution to gradescope to prevent errors.
    # visualise(connected_3)
    print(count_connected(connected_3))  # Should print the integer "3"

    # multidimensional representation of a partial wireframe.
    partial_wireframe = [
        [
            [1, 1, 1, 1, 1],
            [1, 0, 0, 0, 1],
            [1, 0, 0, 0, 1],
            [1, 0, 0, 0, 1],
            [1, 1, 1, 1, 1],
        ], [
            [1, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [1, 0, 0, 0, 1],
        ], [
            [1, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [1, 0, 0, 0, 1],
        ], [
            [1, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [1, 0, 0, 0, 1],
        ], [
            [1, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [1, 0, 0, 0, 1],
        ], [
            [1, 1, 0, 0, 0],
            [1, 0, 0, 0, 0],
            [1, 0, 0, 0, 0],
            [1, 0, 0, 0, 0],
            [1, 1, 1, 1, 1],
        ]
    ]
    # Uncomment the following line of code to visualise the 3d-array using matplotlib.
    # You need to comment this line when submitting your solution to gradescope to prevent errors.
    # visualise(partial_wireframe)
    print(count_connected(partial_wireframe))  # Should print the integer "1"


if __name__ == "__main__":
    main()
