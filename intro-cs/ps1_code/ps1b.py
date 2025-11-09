## 6.100A PSet 1: Part B
## Name:
## Time Spent:
## Collaborators:

##################################################################################
## Get user input for yearly_salary, portion_saved and cost_of_dream_home below ##
##################################################################################
yearly_salary = float(input("Input your yearly salary: "))
portion_saved = float(input("Input your portion saved: "))
cost_of_dream_home = float(input("Input cost of your dream home: "))
semi_annual_raise = float(input("Input your raise amount: "))
#########################################################################
## Initialize other variables you need (if any) for your program below ##
#########################################################################
months=0
portion_down_payment = 0.25
amount_saved = 0
r = 0.05
amount_needed = cost_of_dream_home*portion_down_payment - portion_saved

###############################################################################################
## Determine how many months it would take to get the down payment for your dream home below ## 
###############################################################################################
while(amount_saved <= amount_needed):
    monthly_saved = (yearly_salary/12)*portion_saved
    amount_saved = monthly_saved + (amount_saved*(r/12)) + amount_saved
    months+=1
    if(months%6==0):
        yearly_salary = yearly_salary + (yearly_salary*semi_annual_raise)
        
else:
    print(f"Number of months: {months}")
