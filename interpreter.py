# вариант 36

import argparse

parser = argparse.ArgumentParser()
parser.add_argument("-ip", "--input-path", type=str, default="output.bin")
parser.add_argument("-op", "--output-path", type=str, default="dump.csv")
parser.add_argument("-r", "--range", type=str, default="0-4")

args = parser.parse_args()
from_, to = args.range.split("-")
from_ = int(from_)
to = int(to)
with open(args.input_path, "r") as f:
    src = eval(f.read())

memory = [0] * 64
for command in src:
    op, *args = command
    if op == "load":
        const, address = args
        memory[address] = const
    if op == "read":
        b, c = args
        memory[c] = memory[memory[b]]
    if op == "write":
        b, c = args
        memory[b] = memory[c]
    if op == "popcnt":
        b, c = args
        memory[b] = memory[c].count('1')

print(memory[from_:to])
