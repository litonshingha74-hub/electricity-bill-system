#unit negative hoba na,unit(1 to 75)5tk,unit(76 to 200)7tk,unit(201 to 300)8tk,upto 300 than 10tk,(dohomik ar por dui gor dakata : .2f use)
demand_charge = 50
vat_rate = 0.05

name = input("customer:")
units = float(input("total_unit:"))

if units < 0:
  print(f"unit kkno negative hota para na")
  
else:
  if units <= 75:
    energy_cost = units * 5
    
  elif units <= 200:
    energy_cost =75*5+(units-75)*7
    
  elif units <= 300:
     energy_cost = 75*5+125*7+(units-200)*8
      
  else:
     energy_cost =75*5+125*7+100*8+(units-300)*10
     
  subtotal = energy_cost + demand_charge
  vat = subtotal * vat_rate
  total = subtotal + vat

  print("\n========== receipe ============ ")
  print(f"{name:} ar biddot bill ")  
  print(f"total_units: {units:.2f} ")    
  print(f"energy_cost: {energy_cost:.2f} taka")
  print(f"subtotal cost: {subtotal:.2f} taka")
  print(f"vat cost: {vat:.2f} taka") 
  print(f"total cost: {total:.2f} taka")
  print("Thank you!")
  print("===============================\n")




