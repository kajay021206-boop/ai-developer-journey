import numpy as np
marks_1d=np.array([85,90,78,92])
print("1D Array:",marks_1d)
print("Shape:",marks_1d.shape)

marks_2d=np.array([
    [85,90,78],
    [88,76,95]
])
print("\n2D Array:\n",marks_2d)
print("2D Shape (rows,cols):",marks_2d.shape)

print("First student,second subject:",marks_2d[0,1])
print("All students, first subject:",marks_2d[:,0])

bonus_marks=marks_1d+5
print("After +5 bonus:",bonus_marks)
print("Average marks:",np.mean(marks_1d))
print("Highest marks:",np.max(marks_1d))

inputs=np.array([1.0,2.0,3.0])
weights=np.array([0.5,0.2,0.8])
output=np.dot(inputs,weights)
print("Dot product output:",output)

print("students average:",np.mean(marks_2d, axis=1));
