import numpy as np 
import matplotlib.pyplot as plt 
Cin= 1           # inlet co2 concentration 
# here we change gas flow rate from 1 to 10 
G= np.linspace (1,10,50)
# start =1 , end=10, different values= 50 
# x axis = gasflow rate 
# y axis  =% co2 absorbed 
# there are 3 lines ; k=1 , k=2 , k=3 
# as flow rate increases % co2 absorbed decreases , hhigh k higher absorption 
# green line = (k=3) = highest absorption 
# red line (k=2)= medium ans soo on 
k_values = [1,2,3]
for k in k_values:
    Cout = Cin * np.exp(-k / G)
    efficiency = (Cin - Cout) / Cin * 100
    plt.plot(G, efficiency, label=f"k={k}")

plt.xlabel("Gas Flow Rate")
plt.ylabel("% CO2 Absorbed")
plt.legend()
plt.show()