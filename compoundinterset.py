# compound-interest
p=float(input("enter the principal value"))
r=float(input("enter the rate" ))
t=float(input("enter the time"))
ci=p*(1+r/100)**t-p
print("compund interest",ci)
