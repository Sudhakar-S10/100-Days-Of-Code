import pandas 

data = pandas.read_csv("Day25/Squirrel_Data_Challenge/Squirrel_Data.csv")
print(data["Primary Fur Color"])
grey = 0
red = 0
black = 0
for i in data["Primary Fur Color"] :
    if i == 'Gray' :
        grey += 1
    elif i == 'Black' :
        black += 1
    elif i == 'Cinnamon':
        red += 1
print(grey,red,black)
data_sq = {"Fur color": ['Gray','Black','Red'] ,
        "Count":[grey,red,black]
        }
squi = pandas.DataFrame(data_sq)
squi.to_csv("Day25/Squirrel_Data_Challenge/Squirrel_Count.csv")