filename = "Sample.txt"

with open(filename, "r") as file:
  lines = file.readlines()

  total_lines = len(lines)
  print(f"Total number of lines: {total_lines}")

  if total_lines >= 2:
    print(f"2nd line: {lines[1].strip()}")

  if total_lines >= 4:
    print(f"4th line: {lines[3].strip()}")