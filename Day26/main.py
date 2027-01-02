import pandas

data = pandas.read_csv("Day26/nato_phonetic_alphabet.csv")
data_dict = {row.letter:row.code for (index, row) in data.iterrows() }

name = input("Enter The Name :").upper()
char_list = list(name)
nato_list = [data_dict[char] for char in char_list]
print(nato_list)