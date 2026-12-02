import sys

D = open(sys.argv[1]).read().strip().split('\n')
program = D[0].split()

print("Program:", program[0])

wavepoints = ["r","o","y","g","b","v"]

def calculate_travel(program):
    travel = 0
    start = 0
    for instruction in program:
        target = wavepoints.index(instruction)
        if target > start:
            dist = target - start
        else:
            dist = len(wavepoints) - start + target
        travel += dist
        start = target
    return travel

print(f"Total travel: {calculate_travel(program[0])} steps")


def rearrange_program(program):
    # Rearrange the program to maximize travel distance
    # r should go first, followed by o, y, g, b, v in that order to maximize travel
    return sorted(
        program[0],
        key=lambda x: -wavepoints.index(x)
    )

rearranged_program = rearrange_program(program)
print(f"Maximized travel: {calculate_travel(rearranged_program)} steps")