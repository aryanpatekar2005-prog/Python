filename = "Sample.txt"
with open(filename, "r") as file:
  content = file.read()

  words = content.split()

  if words:
    longest_word = max(words, key=len)
    print(f"The longest word is: {longest_word}")
  else:
    print("The file is empty.")