# Part 1
# file = open("input.txt", "r")

# storage = {}

# for line in file:
#    key = line.strip()
#    if key in storage:
#        storage[key] = storage[key] + 1
#    else:
#        storage[key] = 1
# file.close()

# s_storage = sorted(storage, key=storage.__getitem__, reverse=True)

# print(s_storage[1])
# print(s_storage[2])
# print(type(s_storage[3]))
# print(int(s_storage[1]) * int(s_storage[2]) * int(s_storage[3]))

# Part 2

file = open("input.txt", "r")

storage = {}

for line in file:
    key = line.strip()
    if key in storage:
        storage[key] = storage[key] + 1
    else:
        storage[key] = 1
file.close()

s_storage = sorted(storage, key=storage.__getitem__, reverse=True)

print(s_storage[-1])
print(s_storage[-2])
print(type(s_storage[-3]))
print(int(s_storage[-1]) * int(s_storage[-2]) * int(s_storage[-3]))
