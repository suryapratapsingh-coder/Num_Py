import numpy as np
 
Months = np.array(["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"])
Sales = []

print("----Enter the sales amount for each month----")

for month in Months:
    value = float(input(f"{month}:"))
    Sales.append(value)

Sales= np.array(Sales)

print("\n---  Company Sales Analysis   ---")
print("\n total Sales of the Year:",np.sum(Sales),"$")
print("\n Avarage Monthly Sales:",np.mean(Sales),"$")
print("\n Highest Sales:",np.max(Sales),"$")
print("\n Lowest Sales:",np.min(Sales),"$")

best_month = Months[np.argmax(Sales)]
worst_month = Months[np.argmin(Sales)]

print("\n Best Month:",best_month)
print("\n worst month:",worst_month)

above_avg = Months[Sales>np.mean(Sales)]
below_avg = Months[Sales<np.mean(Sales)]

print("\n Above Average Months:", above_avg)
print("\n Below Average Months:",below_avg)



