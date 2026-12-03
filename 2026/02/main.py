
tape = "roygbv"

# Part 2: Max distance is the tape in reverse order
tapeMax = ["r", "v", "b", "g", "y", "o"]

# Create distance map (red -> orange, red -> violet, et cetera)
distance = {}

for i, a in enumerate(tape):
    distance["$" + a] = 0
    distance[a + "$"] = 0

    for j, b in enumerate(tape):
        distance[a + b] = (j - i) % len(tape) or len(tape)



def calc_dist(_line):
  # Robot always starts at 'r'
  line = "r" + _line + "$"

  total = 0

  for a, b in zip(line, line[1:]):
      total += distance[a + b]

  return total


def rearranged(line):
  return "".join(sorted(line, key=tapeMax.index))


while True:
    try:
        line = input()
        alt = rearranged(line)

        print(calc_dist(alt))

    except EOFError:
        break
