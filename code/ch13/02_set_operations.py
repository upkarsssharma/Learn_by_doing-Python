jan_buyers = {"Asha", "Ravi", "Neha", "Kiran"}
feb_buyers = {"Ravi", "Meera", "Neha", "Sohan"}

print("Union (sab)   :", sorted(jan_buyers | feb_buyers))
print("Common (dono) :", sorted(jan_buyers & feb_buyers))
print("Only Jan      :", sorted(jan_buyers - feb_buyers))
print("Either (not 2):", sorted(jan_buyers ^ feb_buyers))
