file = open("input.txt", "r")

storage = {}

for line in file:
    key = line.strip()
    if key in storage:
        storage[key] = storage[key] + 1
    else:
        storage[key] = 1
file.close()

s_storage = sorted(storage, key=storage.get, reverse=True)

print(s_storage[0])
print(s_storage[1])
print(type(s_storage[2]))
print(int(s_storage[0]) * int(s_storage[1]) * int(s_storage[2]))
