def part_b(yearly_salary, portion_saved, cost_of_dream_home, semi_annual_raise):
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
	return months