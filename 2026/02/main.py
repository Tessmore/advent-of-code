
tape = "roygbv"

# Create distance map (red -> orange, red -> violet, et cetera)
distance = {}

for i, a in enumerate(tape):
    distance["$" + a] = 0
    distance[a + "$"] = 0

    for j, b in enumerate(tape):
        distance[a + b] = (j - i) % len(tape) or len(tape)

total = 0

while True:
    try:
        # Robot always starts at 'r'
        line = "r" + input() + "$"

        for a, b in zip(line, line[1:]):
            # print(total, a, " -> ", b, " plus ", distance[a + b])
            total += distance[a + b]

    except EOFError:
        break

print(total)
