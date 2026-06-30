# String Tokenization

import requests

url = "https://raw.githubusercontent.com/spyguessgame-boop/own_dataset/refs/heads/main/data.txt"

response = requests.get(url)
response.raise_for_status()

text_data = response.text

text_data = text_data[:1000]
print(text_data)

tokens = []
word = ""

# Read each character
for ch in text_data:

    # If character is a letter or number
    if ch.isalnum():
        word += ch

    # If space or punctuation comes
    else:
        if word != "":
            tokens.append(word)
            word = ""

# Add the last word
if word != "":
    tokens.append(word)

print("Tokens:")
print(tokens)

# Total number of tokens
print("Total Tokens:", len(tokens))

# Find the most frequent token manually
max_count = 0
most_token = ""

for i in range(len(tokens)):

    count = 0

    for j in range(len(tokens)):
        if tokens[i] == tokens[j]:
            count += 1

    if count > max_count:
        max_count = count
        most_token = tokens[i]

print("Most Frequent Token:", most_token)
print("Frequency:", max_count)