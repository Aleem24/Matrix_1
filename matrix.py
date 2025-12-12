# Addition
x = [[1,2],
     [3,4]]

y = [[4,3],
     [2,1]]

answer = [[0,0],
          [0,0]]

for i in range(len(x)):
    for j in range(len(x[0])):
        answer[i][j] = x[i][j] + y[i][j]

print(answer)


