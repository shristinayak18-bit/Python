salary=int(input("Enter salary:"))
credit_score=int(input("Enter credit score:"))
if salary>30000 and credit_score<600:
    print("Loan denied")
elif salary>30000 and credit_score>750:
    print("Add bonus eligibility of ₹2,00,000")
    print("Eligible for loan")
    if salary>50000:
        print("Maximum loan up to ₹10,00,000")
    else:
        print("Maximum loan up to ₹5,00,000")
