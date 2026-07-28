# compare_files.py
import sys

def compare_files(file1, file2, ignore_whitespace=False):
    """
    Compares two text files line by line.
    If ignore_whitespace is True, spaces and tabs are ignored when comparing.
    Returns True if files are identical (or only whitespace differences).
    """
    try:
        with open(file1, 'r', encoding='utf-8') as f1, open(file2, 'r', encoding='utf-8') as f2:
            lines1 = f1.readlines()
            lines2 = f2.readlines()
    except FileNotFoundError as e:
        print(f"Error: {e}")
        return False

    # Compare lengths first
    if len(lines1) != len(lines2):
        print(f"Files have different number of lines: {len(lines1)} vs {len(lines2)}")
        # Still compare up to min length
        min_len = min(len(lines1), len(lines2))
    else:
        min_len = len(lines1)

    mismatches = []
    for i in range(min_len):
        line1 = lines1[i]
        line2 = lines2[i]
        if ignore_whitespace:
            # Remove all whitespace characters (spaces, tabs, newlines) for comparison
            comp1 = ''.join(line1.split())
            comp2 = ''.join(line2.split())
        else:
            comp1 = line1.rstrip('\n')
            comp2 = line2.rstrip('\n')
        if comp1 != comp2:
            mismatches.append((i+1, line1.rstrip('\n'), line2.rstrip('\n')))

    # If files had different lengths, also report extra lines after min_len
    if len(lines1) > len(lines2):
        for i in range(min_len, len(lines1)):
            mismatches.append((i+1, lines1[i].rstrip('\n'), "<EOF>"))
    elif len(lines2) > len(lines1):
        for i in range(min_len, len(lines2)):
            mismatches.append((i+1, "<EOF>", lines2[i].rstrip('\n')))

    if mismatches:
        print(f"Found {len(mismatches)} mismatch(es):")
        for line_num, line1, line2 in mismatches:
            print(f"Line {line_num}:")
            print(f"  File1: {line1}")
            print(f"  File2: {line2}")
        return False
    else:
        print("Files are identical (including whitespace)." if not ignore_whitespace else "Files are identical when ignoring whitespace.")
        return True


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python compare_files.py <file1> <file2> [--ignore-whitespace]")
        print("  --ignore-whitespace : ignore spaces and tabs when comparing")
        sys.exit(1)

    file1 = sys.argv[1]
    file2 = sys.argv[2]
    ignore = '--ignore-whitespace' in sys.argv

    compare_files(file1, file2, ignore)