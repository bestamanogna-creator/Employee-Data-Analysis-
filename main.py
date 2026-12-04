import pandas as pd
import matplotlib.pyplot as plt
from employee import Employee

def load_data():
    try:
        data = pd.read_csv("employees.csv")
        print("\nEmployee data loaded successfully!")
        return data
    except FileNotFoundError:
        print("Error: employees.csv not found!")
        return None


def display_employees(data):
    print("\n--- Employee Details ---")
    print(data.to_string(index=False))


def average_salary(data):
    avg = data["Salary"].mean()
    print("\nAverage Salary:", round(avg, 2))


def department_count(data):
    count = data["Department"].value_counts()
    print("\n--- Department Count ---")
    print(count)


def filter_salary(data):
    threshold = float(input("Enter salary threshold: "))

    filtered = data[data["Salary"] > threshold]

    print("\nEmployees earning above", threshold)
    print(filtered.to_string(index=False))

    filtered.to_csv("filtered_employees.csv", index=False)
    print("\nFiltered data saved to filtered_employees.csv")


def salary_details(data):
    highest = data.loc[data["Salary"].idxmax()]
    lowest = data.loc[data["Salary"].idxmin()]

    print("\n--- Highest Paid Employee ---")
    print(highest)

    print("\n--- Lowest Paid Employee ---")
    print(lowest)


def search_employee(data):
    emp_id = int(input("Enter Employee ID: "))

    result = data[data["EmployeeID"] == emp_id]

    if not result.empty:
        print("\nEmployee Found:")
        print(result.to_string(index=False))
    else:
        print("Employee not found!")


def department_salary(data):
    summary = data.groupby("Department")["Salary"].mean()

    print("\n--- Average Salary by Department ---")
    print(summary)

    summary.to_csv("department_summary.csv")
    print("\nDepartment report saved!")


def salary_chart(data):
    summary = data.groupby("Department")["Salary"].mean()

    summary.plot(kind="bar", color="skyblue")

    plt.title("Average Salary by Department")
    plt.xlabel("Department")
    plt.ylabel("Average Salary")
    plt.tight_layout()

    plt.savefig("salary_chart.png")
    plt.show()

    print("Chart saved as salary_chart.png")


def employee_oop(data):
    emp_id = int(input("Enter Employee ID: "))

    result = data[data["EmployeeID"] == emp_id]

    if not result.empty:
        row = result.iloc[0]

        emp = Employee(
            row["EmployeeID"],
            row["Name"],
            row["Age"],
            row["Department"],
            row["Salary"],
            row["Experience"]
        )

        print("\n--- Employee Object Details ---")
        emp.display_details()
    else:
        print("Employee not found!")


data = load_data()

if data is not None:

    while True:
        print("\n====== EMPLOYEE DATA ANALYSIS SYSTEM ======")
        print("1. Display All Employees")
        print("2. Calculate Average Salary")
        print("3. Department Employee Count")
        print("4. Filter Employees by Salary")
        print("5. Highest and Lowest Salary")
        print("6. Search Employee by ID")
        print("7. Department-wise Salary Analysis")
        print("8. Generate Salary Chart")
        print("9. Display Employee using OOP")
        print("10. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            display_employees(data)

        elif choice == "2":
            average_salary(data)

        elif choice == "3":
            department_count(data)

        elif choice == "4":
            filter_salary(data)

        elif choice == "5":
            salary_details(data)

        elif choice == "6":
            search_employee(data)

        elif choice == "7":
            department_salary(data)

        elif choice == "8":
            salary_chart(data)

        elif choice == "9":
            employee_oop(data)

        elif choice == "10":
            print("Thank you for using Employee Data Analysis System!")
            break

        else:
            print("Invalid choice! Please try again.")
