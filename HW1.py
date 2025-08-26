import numpy as np

#1

temps = np.array([15.2, 16.8, 14.5, 17.0, 16.1])

summ = np.sum(temps)
meann = np.mean(temps)
minn = np.min(temps)
maxx = np.max(temps)

#2

h1 = np.array([45, 50, 47])
h2 = np.array([48, 46, 52])

summ =h1 + h2
prod = h1 * h2

#3
X = np.array([
  [20.1, 20.3, 19.8],
  [21.0, 20.7, 20.2],
  [19.5, 19.8, 19.3],
  [20.8, 21.1, 20.6]
])

mean_col = np.mean(X, axis=0)
sum_lines = np.sum(X, axis=1)
dispers_col = np.var(X, axis=0, ddof=1)
min_dispers_col = np.argmin(dispers_col)

#4
matrix = np.array([
  [20.1, 20.3, 19.8],
  [21.0, 20.7, 20.2],
  [19.5, 19.8, 19.3],
  [20.8, 21.1, 20.6]
])


col_min = np.min(X, axis=0)
col_max = np.max(X, axis=0)

col_range = col_max - col_min

xz = [(matrix[:, i] - np.min(matrix[:, i])) / (np.max(matrix[:, i]) - np.min(matrix[:, i])) for i in range(3)]


#4

ph = np.array([
  [7.1, 7.4, 7.0],
  [6.9, 7.2, 7.1],
  [7.3, 7.5, 7.2],
  [7.0, 7.1, 6.8],
  [6.8, 6.9, 6.7],
  [7.4, 7.6, 7.3]
])

mean_lines = np.mean(ph, axis=1)
sum_col = np.sum(ph, axis=0)
sum_lines = np.sum(ph, axis=1)
dispers_col = np.var(ph, axis=0, ddof=1)


#6

consumption = np.array([
  [ 8,  6,  5],  # Mon
  [10,  7,  6],  # Tue
  [ 9,  8,  7],  # Wed
  [11, 10,  9],  # Thu
  [14, 12, 11],  # Fri
  [16, 15, 13],  # Sat
  [12, 11, 10]   # Sun
])
days = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
houses = ['H1','H2','H3']

sum_col = np.sum(consumption, axis=0)

sum_lines = np.sum(consumption, axis=1)

mean_col = np.mean(consumption, axis=0)

max_lines = np.argmax(sum_lines)

var_col = np.var(consumption, axis=0, ddof=1)

#7

sensors = np.array([
 [15, 101, 20, 0.5],
 [16, 100, 21, 0.6],
 [15, 102, 19, 0.4],
 [17, 103, 22, 0.7],
 [18, 104, 23, 0.6],
 [19, 105, 24, 0.8],
 [17, 103, 22, 0.5]
 ])

types = ['TempSensor','PressureSensor','FlowSensor','VibrationSensor']

sum_col = np.sum(sensors, axis=0)

mean_col = np.mean(sensors, axis=0)

var_col = np.var(sensors, axis=0)

max_col = np.argmax(sum_col)




