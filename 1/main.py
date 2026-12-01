'''
advent of code
12/1/26
'''

from pathlib import Path
import math

script_dir = Path(__file__).parent
file_path = script_dir / "input.txt"

def print_most_common(sorted_ids):
    top_three = list(sorted_ids.keys())[:3]
    print("most common items product: ", math.prod(top_three))

def print_least_common(sorted_ids):
    bottom_three = list(sorted_ids.keys())[-3:]
    print("least common items product: ", math.prod(bottom_three))

def answer_undefined():
    print('answer undefined!')
    exit()

def main():
    with open(file_path, "r") as file:
        content = file.read()

    id_count = {}

    for line in content.strip().split("\n"):
        new_id = int(line)
        if new_id in id_count:
            id_count[new_id] = id_count[new_id] + 1
        else:
            id_count[new_id] = 1

    sorted_ids = dict(sorted(id_count.items(), key=lambda item: item[1], reverse=True))

    counts = list(sorted_ids.values())

    if len(counts) > 3:
        if counts[2] == counts[3] or counts[-2] == counts[-3]:
            answer_undefined()
        print_most_common(sorted_ids)
        print_least_common(sorted_ids)
    elif len(counts) == 3:
        print_most_common(sorted_ids)
        print_least_common(sorted_ids)
    else:
        print('answer undefined!')

if __name__ == "__main__":
    main()