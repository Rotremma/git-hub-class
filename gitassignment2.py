def salarycal():
    # onehour = 2000
    hours = float(input("how many hours did you work? "))
    rate = float(input("what is your hourly rate? "))
    monthly_salary = hours * rate
    print(monthly_salary)
    print(f"your monthly salary is {monthly_salary}")

    rerun = input("another month? 1.yes 2.no? ")
    if rerun == "1":
        salarycal()
    else:
        print("thanks for using this service")


salarycal()