from collections import Counter

with open("inp1.txt") as f:
    data = f.read().splitlines()

data = list(map(int, data))

ans = 1
for num in Counter(data).most_common(3):
    ans *= num[0]
print(ans)


ans = 1
for num in Counter(data).most_common()[-3:]:
    # print(num)
    ans *= num[0]
print(ans)
