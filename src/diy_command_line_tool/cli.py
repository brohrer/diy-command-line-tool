import os
import sys


def boop():
    print("☺ BOOP ☺")


def grep_py_files():
    if len(sys.argv) == 1:
        print("    Usage:")
        print("      greppy <searchterm>")
        return

    searchterm = sys.argv[1]

    for root, dirs, files in os.walk("."):
        for file in files:
            if file[-3:] == ".py":
                pathname = os.path.join(root, file)
                with open(
                    pathname,
                    mode="rt",
                    encoding='utf-8',
                    errors='ignore',
                ) as f:
                    lines = f.readlines()
                    for i_line, line in enumerate(lines):
                        if line.find(searchterm) >= 0:
                            print(f"{pathname},L{i_line}: {line.strip()}")
