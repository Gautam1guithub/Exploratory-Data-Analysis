from matplotlib import pyplot as plt
import numpy as np
import csv
from collections import Counter
import pandas as pd

# plt.style.use('fivethirtyeight')

# x =[10,20,30,40,50,60]
# y_salary =[10000,20000,12000,40000,50000,60000]

# plt.plot(x,y_salary,color ='b',marker ='.',linewidth =2,label ='Data_engineer')

# z_salary =[12000,20000,14000,30000,45000,23000]

# plt.plot(x,z_salary,':',color ='k',marker ='o',linewidth=3,label ='data_analyst')

# plt.xlabel("Age")
# plt.ylabel("Salary")
# plt.title("Salary by age")
# plt.legend()
# plt.grid()                                         # plt.grid() dabbe banane ke liye
#                                                    # plt.legend() => label dene ke liye
# plt.show()                                         # linewidth => line ki chodai
#                                                    # linestyle => line kis tarah ki rakhni ha

# --------------------------------------------------------------
# Bar,horizontal_bars

# plt.style.use("fivethirtyeight")

# ages_x =[25,26,27,28,29,30,31,32,33,34,35]

# x_indexes =np.arange(len(ages_x))
# width =0.25

# dev_y =[38496,42000,46752,49320,53200,56000,62316,64928,67317,68748,73752]     # width =bar ki chodai
# plt.bar(x_indexes -width,dev_y,width =width,                                   # x_indexes =np.arange(len(ages_x)) => index position generate karne ke liye 0,1,2,3 etc
#         color ='g',label ='All Devs')                                          # xticks => dubara se index ko number banane ke liye
#                                                                                #  .tight_layout() => overlaping se bachane ke liye
# py_dev_y =[45372,48876,53850,57287,63016,
#            65998,70003,70000,71496,75370,83640]
# plt.bar(x_indexes,py_dev_y,width =width,color='b',label='python')

# js_dev_y =[37810,43515,46823,49293,53437,
#            56373,62375,66674,68745,68746,74583]
# plt.bar(x_indexes + width,js_dev_y,width =width,
#         color ='k',label='Javascript')

# plt.legend()

# plt.title("median Salary (usd) by age")
# plt.xlabel("Ages")
# plt.ylabel("Median Salary (usd)")
# plt.xticks(ticks=x_indexes, labels=ages_x)

# plt.tight_layout()

# plt.show()

# -------------------------------------------------------

# data =pd.read_csv("C:\\Users\\gauta\Downloads\\data.csv")
# ids =(data['Responder_id'])
# lang_response =data['LanguagesWorkedWith']


# language_counter =Counter()                                           # counter method count the number of row items appeared  like python :1,javascript :2 etc
    
# for row in lang_response:
#     language_counter.update(row.split(';'))    #.update() function update the counter() function

# language_counter.most_common(15)                                   # most common nikalne ke kaam ati ha jese top 15   ** Tuple me answer deta ha

# language =[]
# popularity =[]

# for item in language_counter.most_common(15):
#     language.append(item[0])
#     popularity.append(item[1])

# language.reverse()         # reverse function result ko ulta kar deta ha
# popularity.reverse()

# ------------------------------------------------------------------

# Pie chart

# plt.style.use("fivethirtyeight")

# Slices =[59219,55466,47544,36443,35917]
# labels =['Javascript','HTML/CSS','SQL','Python','Java']
# explode =[0,0,0,0.1,0]

# plt.pie(Slices,labels =labels,explode =explode,shadow =True,      # explode => kisi ek tukde ko bahar nikalna
#         startangle=90,autopct='%1.1f%%',                          # startangle => startangle kitna rakhna ha
#         wedgeprops={'edgecolor':'green'})                         # wedgeprops => Corners ko color dene ke liye jese circle ke curved surface area parr

# plt.title("Pie chart")
# plt.tight_layout()

# plt.show()

# minutes =[1,2,3,4,5,6,7,8,9]

# player1 =[1,2,3,3,4,4,4,4,5]
# player2 =[1,1,1,1,2,2,2,3,4]
# player3 =[1,1,1,2,2,2,3,3,3]

# labels =['player1','player2','player3']
# colors =['#6d904f','#fc4f30','#008fd5']

# plt.stackplot(minutes,player1,player2,player3,labels =labels,colors =colors)
# plt.legend()

# plt.show()

