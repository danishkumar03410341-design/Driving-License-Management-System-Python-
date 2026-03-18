
licenses = []

def apply_license():
    name = input("Enter Applicant Name: ")
    age = int(input("Enter Age: "))
    
    print("Select License Type:")
    print("1. Bike")
    print("2. Car")
    print("3. Bus")
    print("4. Truck")
    
    choice = input("Enter choice: ")
    
    if choice == "1":
        license_type = "Bike"
    elif choice == "2":
        license_type = "Car"
    elif choice == "3":
        license_type = "Bus"
    elif choice == "4":
        license_type = "Truck"
    else:
        print("Invalid choice!")
        return
    
    if (license_type == "Bike" and age < 18) or (license_type in ["Car", "Bus", "Truck"] and age < 21):
        print("Not eligible for this license type.\n")
        return
    
    license_data = {
        "name": name,
        "age": age,
        "type": license_type,
        "status": "Approved"
    }
    
    licenses.append(license_data)
    print(f"{license_type} License Approved for {name}.\n")


def view_licenses():
    if not licenses:
        print("No licenses found.\n")
    else:
        print("\n===== License Records =====")
        for l in licenses:
            print("-------------------------")
            print("Name:", l["name"])
            print("Age:", l["age"])
            print("Type:", l["type"])
            print("Status:", l["status"])
        print()


def check_license():
    name = input("Enter name to check license: ")
    for l in licenses:
        if l["name"].lower() == name.lower():
            print(f"License Found! Type: {l['type']}, Status: {l['status']}\n")
            return
    print("No license found for this person.\n")


while True:
    print("===== Driving License Management System =====")
    print("1. Apply for License")
    print("2. View All Licenses")
    print("3. Check License Status")
    print("4. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        apply_license()
    elif choice == "2":
        view_licenses()
    elif choice == "3":
        check_license()
    elif choice == "4":
        print("System Closed")
        break
    else:
        print("Invalid choice\n")