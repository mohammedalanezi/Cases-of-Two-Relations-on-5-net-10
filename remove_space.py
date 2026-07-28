# remove_spaces.py
import sys

def remove_spaces(input_path, output_path):
    with open(input_path, 'r') as infile:
        lines = infile.readlines()
    with open(output_path, 'w') as outfile:
        for line in lines:
            outfile.write(line.replace(' ', ''))   # removes all spaces inside the line

if __name__ == '__main__':
    # You can pass file names as arguments, or hardcode them.
    if len(sys.argv) == 3:
        remove_spaces(sys.argv[1], sys.argv[2])
    else:
        remove_spaces('all-sort.txt', 'all-sort_nospace.txt')