import sys

file_path = sys.argv[1]

with open(file_path) as f:
    nums = [int(line.strip()) for line in f if line.strip()]

nums.sort()
n = len(nums)

if n % 2 == 1:
    median = nums[n // 2]
else:
    median = (nums[n // 2 - 1] + nums[n // 2]) // 2

moves = sum(abs(x - median) for x in nums)

if moves <= 20:
    print(moves)
else:
    print("20 ходов недостаточно для приведения всех элементов массива к одному числу")
