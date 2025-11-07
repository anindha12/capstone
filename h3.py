outputFile = open("Updatedfile.txt", "w")

inputFile = open("Code.txt", "r")

lines_seen_so_far = set()
print("Removing duplicate lines...")
for line in inputFile:
    if line not in lines_seen_so_far:
        outputFile.write(line)
        lines_seen_so_far.add(line)