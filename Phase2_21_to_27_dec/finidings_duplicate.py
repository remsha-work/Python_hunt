lists = [3,1,2,3,1]
result = []
for l in lists:
    if l not in result:
        result.append(l)
print(result)
