# вариант 36

import argparse
import json

parser = argparse.ArgumentParser()
parser.add_argument("-ip", "--input-path", type=str, default="input.json")
parser.add_argument("-op", "--output-path", type=str, default="output.bin")
parser.add_argument("-t", "--test", type=int, default=0)

args = parser.parse_args()
with open(args.input_path, "r") as f:
    src = f.read()

programm = json.loads(src)
output = []
for i in programm:
    output.append(list(i.values()))

with open(args.output_path, "w") as f:
    f.write(str(output))

if args.test:
    print(output)
