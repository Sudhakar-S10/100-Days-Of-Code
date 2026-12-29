with open("Day24/mail_merge/Input/Letters/starting_letter.txt",'r') as letter :
    content = letter.readlines()
with open("Day24/mail_merge/Input/Names/invited_names.txt") as names :
    name_content = names.readlines()

def letter_generator(name):
    with open(f"Day24/mail_merge/Output/ReadyToSend/{name}.txt",mode="w") as edit_letter :
        for sentence in content :
            edit_letter.write(sentence)

for i in name_content :
    name = i.strip()
    content[0] = 'Dear '+name+',\n'
    letter_generator(name)