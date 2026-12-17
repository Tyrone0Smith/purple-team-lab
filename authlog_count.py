#!/usr/bin/env python3
# Counts successful SSH logins in an auth.log file.

import sys

# Take the file path from the command line:  python3 count.py <LOGFILE>
logfile = sys.argv[1]

count = 0


# Open the file and look at it one line at a time
with open(logfile) as f:
    for line in f:
        if "Failed password" in line:
            count = count + 1

print(f"Failed logins: {count}")
