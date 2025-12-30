#Program Name: Vehicle Inventory Program
#Program Author: Jon Langan      Date: 4/09/23
#Program Objective: Running an "Automobile" class to be used by a car dealership
#as a vehicle inventory program. Class must include proper attributes. Program
#must also include a constructor, add/remove abilities, and capabilites to
#update vehicle information in inventory.
#------------------------------------------------------------------------
#Psuedocode:
#    1. Begin program with displaying what program is intended for
#    2. Intialize Automobile class and variables "init". This is considered
#        a constructor
#    3. Define "add vehicle" function and collect user input for car info
#    4. Define built-in "str" method that will turn the returning variables
#        from "add vehicle" function as a readable string
#    5. Intialize "CarList" list outside of class
#    6. Define "edit" function and ask what inventory entry needs edited
#        before taking new car info
#    7. Define main menu and user options
#    8. Include simple if/else branching path for each user option: add, delete,
#        show inventory, update inventory, export inventory, and quit program
#    9. The "if __name__" clause executes all top level code if imported but
#        not functions
#    10. Run program and allow user menu to intialize...
#------------------------------------------------------------------------

CarList = []
       
from pathlib import Path
import csv

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "vehicles.csv"

vehicles = []

with open(DATA_FILE, newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        vehicles.append(row)
    
def clean_vehicle(row):
    # helper: safe get + strip
    def s(key):
        val = row.get(key, "")
        return val.strip() if isinstance(val, str) else val

    # helper: parse numbers safely
    def to_int(val):
        val = s(val) if isinstance(val, str) else val
        if val in ("", None):
            return None
        return int(float(str(val).replace(",", "")))

    def to_float(val):
        val = s(val) if isinstance(val, str) else val
        if val in ("", None):
            return None
        return float(str(val).replace(",", "").replace("$", ""))

    return {
        "make": s("manufacturer").title(),
        "model": s("model").title(),
        "year": to_int("year"),
        "price": to_float("price"),
        "mileage": to_int("odometer"),
    }
inventory = []
for v in vehicles:
    car = clean_vehicle(v)
    if car["make"] and car["model"] and car["year"] and car["price"] is not None:
        inventory.append(car)

#Simple inventory program for car dealership lot
print("Automobile inventory for lot")
class Automobile:
    def __init__(self, make="", model="", color="", year=0, mileage=0, price=0.0):
        self.make = make
        self.model = model
        self.color = color
        self.year = int(year) if year not in ("", None) else 0
        self.mileage = int(mileage) if mileage not in ("", None) else 0
        self.price = float(price) if price not in ("", None) else 0.0

    def add_vehicle(self):
        self.make = input("Enter make: ").strip().title()
        self.model = input("Enter model: ").strip().title()
        self.color = input("Enter color: ").strip().title()
        self.year = int(input("Enter year: "))
        self.mileage = int(input("Enter mileage: "))
        raw = input("Enter price: ").replace("$", "").replace(",", "").strip()
        self.price = float(raw)

    def __str__(self):
        return f"{self.year} {self.make} {self.model} Color: {self.color} Mileage: {self.mileage} Price: ${self.price:.2f}"
    
# after inventory is built (list of dicts)
for d in inventory[:100]:
    CarList.append(Automobile(
        make=d["make"],
        model=d["model"],
        color="",
        year=d["year"] or 0,
        mileage=d["mileage"] or 0,
        price=d["price"] or 0.0
    ))

def edit(CarList):
    if not CarList:
        print("Inventory is empty.")
        return

    print(CarList)
    pos = int(input("Enter numerical spot of car being edited: "))

    if pos < 1 or pos > len(CarList):
        print("Invalid selection.")
        return

    # Collect new values
    make = input("Enter new make: ").title()
    model = input("Enter new model: ").title()
    year = int(input("Enter new year: "))
    mileage = int(input("Enter new mileage: "))
    price = float(input("Enter new price: "))

    # Replace entry
    CarList[pos - 1] = f"{year} {make} {model} Mileage: {mileage} Price: ${price:.2f}"

    print("Car updated!")

        
def main():
    menu = {}
    menu["1"]="Add Car."     #Defining each user option capable of being
    menu["2"]="Delete Car."     #selected and utilized
    menu["3"]="Update Inventory."
    menu["4"]="Show Inventory."
    menu["5"]="Export Complete Car Inventory."
    menu["6"]="Quit."
        
user = True
while user:    # Creating user menu to be displayed on-screen
    print("""     
    1. Add A Car
    2. Delete A Car
    3. Update Inventory
    4. Show Inventory
    5. Export Inventory
    6. Quit
    """)  # Simple branching if-else path for user options

    ans = input("What would you like to do? ")

    if ans == "1":   # Add Inv entry
        car = Automobile()
        car.add_vehicle()
        CarList.append(car)

    elif ans == "2":  # Delete Inv entry
        if len(CarList) < 1:
            print("Currently no vehicles in inventory...")
            continue

        print(CarList)
        item = int(input("Enter numerical spot of car being deleted: "))

        if item < 1 or item > len(CarList):
            print("Invalid entry...")
        else:
            CarList.remove(CarList[item - 1])
            print("\nThis car has been deleted.")

    elif ans == "3":  # Update Inv entry
        edit(CarList)

    elif ans == "4":  # Show Inventory
        if not CarList:
            print("Inventory is empty.")
        else:
            for i, car in enumerate(CarList, start=1):
                print(i, "-", str(car))

    elif ans == "5":  # Export
        with open("vip.txt", "w", encoding="utf-8") as f:
            f.write(str(CarList))
        print("Success! Vehicle Inventory Program (VIP) file available on desktop!")

    elif ans == "6":  # End
        print("\nEnding program...")
        break

    elif ans != "":  # Invalid
        print("\nPlease pick an option from the list.")

if __name__ == "__main__": main()