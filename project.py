import pandas as pd
import numpy as np
import os

os.makedirs("output", exist_ok=True)

students = pd.DataFrame([
    [101,"Asha","CSE",92,80,79,95], [102,"Ravi","ECE",67,72,np.nan,81],
    [103,"Meena","CSE",45,52,58,60], [101,"Asha","CSE",92,80,79,95],
    [104,"Sameer","MCH",np.nan,66,70,74], [105,"Nisha","ECE",88,91,85,98],
    [106,"Arjun","CSE",35,48,42,68], [107,"Priya","MCH",76,82,80,89]
], columns=["id","name","department","maths","science","english","attendance"])

sales = pd.DataFrame([
    [5001,"Laptop","Electronics","North",3,45000],
    [5002,"Phone","Electronics","South",5,18000],
    [5003,"Chair","Furniture","East",2,4500],
    [5004,"Table","Furniture","West",1,8500],
    [5005,"Headphones","Electronics","North",8,1500],
    [5006,"Notebook","Stationery","South",20,50]
], columns=["order_id","product","category","region","quantity","price"])

def student_report():
    df = students.copy()
    print("\nMissing values before cleaning:\n", df.isnull().sum())
    df = df.drop_duplicates("id")
    for col in ["maths", "science", "english"]:
        df[col] = df[col].fillna(df[col].mean())
    df["attendance"] = df["attendance"].fillna(df["attendance"].median())
    df["total"] = df[["maths","science","english"]].sum(axis=1)
    df["percentage"] = df["total"] / 3
    df["grade"] = np.where(df.percentage >= 90, "A",
                    np.where(df.percentage >= 75, "B",
                    np.where(df.percentage >= 60, "C",
                    np.where(df.percentage >= 40, "D", "F"))))
    df["result"] = np.where(df[["maths","science","english"]].min(axis=1) >= 35, "Pass", "Fail")
    print("\nSTUDENT REPORT\n", df.round(2).to_string(index=False))
    print("\nDepartment summary:\n", df.groupby("department")["total"].agg(["mean","min","max","count"]))
    print("\nTop 5 students:\n", df.nlargest(5, "percentage")[["name","percentage","grade"]])
    df.to_csv("output/student_report.csv", index=False)
    choice = input("\nFilter by department? (y/n): ")
    if choice.lower() == "y":
        dept = input("Enter department: ")
        print(df[df.department.str.upper() == dept.upper()])
    df.sort_values("percentage", ascending=False).to_csv("output/sorted_students.csv", index=False)
    print("Student reports saved in output folder.")

def sales_report():
    df = sales.copy()
    df = df.drop_duplicates("order_id")
    df["revenue"] = df["quantity"] * df["price"]
    print("\nBUSINESS SALES REPORT")
    print("Total revenue: Rs.", df.revenue.sum())
    print("Average order value: Rs.", round(df.revenue.mean(), 2))
    print("\nRevenue by region:\n", df.groupby("region").revenue.sum())
    print("\nRevenue by category:\n", df.groupby("category").revenue.sum())
    product = df.groupby("product").revenue.sum()
    print("\nBest product:", product.idxmax())
    print("Worst product:", product.idxmin())
    df.to_csv("output/sales_report.csv", index=False)
    print("Sales report saved in output folder.")

while True:
    print("\nSTUDENT AND BUSINESS DATA ANALYSIS")
    print("1. Student analysis")
    print("2. Business sales analysis")
    print("3. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        student_report()
    elif choice == "2":
        sales_report()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice.")