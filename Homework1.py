# %%
#import libraries
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

# %%
#Create data frame
customerdf = {"purchased_amounts" : [25, 30, 35, 40, 42, 45, 46, 50, 52, 55, 60, 62, 65, 68, 70],
"satisfaction_A" : [4.2, 4.5, 4.8, 4.6, 4.9, 4.7, 4.4, 4.3, 4.6, 4.8],
"satisfaction_B" : [3.8, 3.6, 3.9, 3.7, 3.5, 3.8, 3.6, 3.4, 3.7, 3.9]}

print(customerdf)

# %%
#create histogram
data = customerdf['purchased_amounts']

plt.hist(data)
plt.show

# %%
#create boxplot
bdata = [customerdf['satisfaction_A'],customerdf['satisfaction_B']]
plt.boxplot(bdata)
plt.show

# %%
#age vs. purchase amount
a_vs_p={'customer_age' :  [22, 25, 28, 30, 34, 36, 38, 40, 42, 45, 48, 50, 52, 54, 57],
'purchase_amount' : [25, 30, 35, 40, 42, 45, 46, 50, 52, 55, 60, 62, 65, 68, 70]}

# %%
#create x and y
x= a_vs_p['customer_age']
y = a_vs_p['purchase_amount']

plt.scatter(x,y,alpha=.07)
plt.show


# %%
plt.hexbin(x,y,gridsize=12)
plt.colorbar()
plt.show()

# %%
#create comparing categories dataframe

cat_data = {'days' : ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
'avg_daily_purchases' : [20, 25, 23, 26, 35, 40, 38],
'customer_visits' : [50, 55, 52, 58, 80, 95, 90]}

# %%
#create barplot for avg_daily_purchases

plt.bar(cat_data['days'],cat_data['avg_daily_purchases'])
plt.show

# %%
#create barplot for customer_visits
plt.bar(cat_data['days'],cat_data['customer_visits'])
plt.show()

# %%
import numpy as np

spending = [25, 30, 35, 40, 42, 45, 46, 50, 52, 55]
satisfaction = [3.6, 3.8, 4.0, 4.1, 4.2, 4.3, 4.5, 4.7, 4.8, 4.9]
loyalty = [2.0, 2.5, 3.0, 3.4, 3.8, 4.0, 4.3, 4.6, 4.7, 5.0]


correlation_matrix = np.vstack([satisfaction,loyalty,spending]).T

print(np.corrcoef(correlation_matrix,rowvar= False))
sns.heatmap(correlation_matrix,annot= True,cmap= 'coolwarm')





# %%
import numpy as np
months = np.arange(1, 13)
sales_online = [200, 210, 230, 250, 280, 300, 320, 310, 305, 295, 280, 260]
sales_store  = [180, 190, 200, 220, 240, 250, 270, 265, 260, 255, 240, 220]

months_salesonline =plt.plot(months,sales_online, label ='online')
months_salesstore = plt.plot(months,sales_store, label = 'store')

sea = [months_salesonline,months_salesstore]

plt.xlabel("months")
plt.ylabel("sales")
plt.legend()
plt.show()



# %%
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np

age_A = [25, 28, 30, 35, 38, 42, 45]
income_A = [40, 42, 43, 46, 48, 50, 52]
spend_A = [28, 30, 32, 35, 38, 40, 42]

fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')

agea_scatter_income = ax.scatter(age_A,income_A, label = 'A_income')
agea_scatter_spend = ax.scatter(age_A,spend_A, label = 'A_spend') 

age_B = [30, 32, 36, 38, 42, 44, 48]
income_B = [45, 48, 50, 52, 54, 56, 58]
spend_B = [35, 36, 38, 40, 42, 45, 48]

ageb_scatter_income = ax.scatter(age_B,income_B, label = 'B_income')
ageb_scatter_spend = ax.scatter(age_B,spend_B, label = 'B_spend')
plt.legend()
plt.show ()


# %%
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np

fig = plt.figure(figsize=(20, 16))
ax = fig.add_subplot(111, projection='3d')

age_A = [25, 28, 30, 35, 38, 42, 45]
income_A = [40, 42, 43, 46, 48, 50, 52]
spend_A = [28, 30, 32, 35, 38, 40, 42]
agea_scatter_A = ax.scatter(age_A,income_A,spend_A, label = 'A')


age_B = [30, 32, 36, 38, 42, 44, 48]
income_B = [45, 48, 50, 52, 54, 56, 58]
spend_B = [35, 36, 38, 40, 42, 45, 48]
agea_scatter_B = ax.scatter(age_B,income_B,spend_B, label = 'B')

ax.set_xlabel('age')
ax.set_ylabel('income')
ax.set_zlabel('spending')

plt.legend()
plt.show ()



