# Part 1
# return the distance between current point and next point
def next_char_dist(current_char, next_char):
    dist = 0
    not_found = True
    while not_found:
        starting_index = (
            lst.index(current_char) + 1
            if dist == 0 and lst.index(current_char) + 1 < len(lst)
            else 0
        )
        for point in lst[starting_index:]:
            dist += 1
            if point == next_char:
                not_found = False
                break
    print(f"Distance from {current_char} to {next_char} is {dist}")
    return dist


# red (r), orange (o), yellow (y), green (g), blue (b), and violet (v)
lst = ["r", "o", "y", "g", "b", "v"]
path = []
dist_covered = 0
current_point = ""
file = open("input.txt", "r")

# store the input in a variable
for line in file:
    for char in line.strip():
        path.append(char)
print(f"{path=}")
for point in path:
    if current_point == "":
        current_point = "r"
    dist_covered += next_char_dist(current_point, point)
    current_point = point

print(f"{dist_covered=}")
