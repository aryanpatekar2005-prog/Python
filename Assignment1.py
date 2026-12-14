filename = "Sample.txt"
vowels = "aeiouAEIOU"
cnt = 0
with open(filename, "r") as file:
  content = file.read()
  for char in content:
    if char in vowels:
        cnt += 1

print(f"Total vowels in the file: {cnt}")