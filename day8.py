''' print("PIZZAS MENUS:"
     "\n1.Normal pizza"
     "\n2.Delux pizza") 
pizza = int(input("Enter your choice: 1 or 2: "))
print("pizza types:" \
        "\n1.Veg pizza"
        "\n2.Non veg pizza")
pizza_type = int(input("Enter your choice: 1 or 2: "))
cheesy = input("Do you want extra cheesy? (yes/no): ")
Toppings = input("Do you want extra toppings? (yes/no): ")
Water = input("Do you want waterbottle? (yes/no): ")
if Water == "yes":
    print("Waterbottle added to your order.")'''


'''# Pizza Bill Generator
total = 0
print("Pizza Categories")
print("1. Normal")
print("2. Delux")
pizza = int(input("Enter your Choice [1 or 2]: "))
if pizza == 1:
    base_price = 400
elif pizza == 2:
    base_price = 500
else:
    print("Invalid Choice")
    exit()
total += base_price
print("\nPizza Types")
print("1. Veg")
print("2. Non Veg")
ptype = int(input("Enter your Choice [1 or 2]: "))

cheese = int(input("\nEnter Cheese? [1.Yes or 2.NO]: "))
if cheese == 1:
    total += 100

topping = int(input("Enter Topping? [1.Yes or 2.NO]: "))
if topping == 1:
    total += 100

water = int(input("\nDo you want Water Bottles? [1.Yes or 2.NO]: "))
water_cost = 0
if water == 1:
    bottles = int(input("How many bottles?: "))
    water_cost = bottles * 20
    total += water_cost

ketchup = int(input("\nDo you want Ketchup? [1.Yes or 2.NO]: "))
ketchup_cost = 0
if ketchup == 1:
    packets = int(input("How many Packets?: "))
    ketchup_cost = packets * 5
    total += ketchup_cost

soft = int(input("\nDo you want Soft Drinks? [1.Yes or 2.NO]: "))
soft_cost = 0
if soft == 1:
    cans = int(input("How many Cans?: "))
    soft_cost = cans * 75
    total += soft_cost

takeaway = int(input("\nIs it a Take Away? [1.Yes or 2.NO]: "))
takeaway_charge = 0
if takeaway == 1:
    takeaway_charge = 20
    total += takeaway_charge

gst = total * 0.18
net_amount = total + gst

print("\n------------------------------")
print("** Pizza Bill Generator **")
print("------------------------------")
print(f"Base Price        = {base_price}")
print(f"Extra Cheese      = {100 if cheese == 1 else 0}")
print(f"Extra Toppings    = {100 if topping == 1 else 0}")
print(f"Water Bottle      = {water_cost}")
print(f"Ketchup Packets   = {ketchup_cost}")
print(f"Soft Drinks       = {soft_cost}")
print(f"Take Away Charges = {takeaway_charge}")
print("------------------------------")
print(f"Total Cost        = {total}")
print(f"GST Charges       = {round(gst,1)}")
print("------------------------------")
print(f"Net Amount Payable = {round(net_amount,1)}")'''



'''stack=[]
while True:
    print("\n 1.Push 2.Pop 3.Display 4.Exit")
    choice=int(input("Enter your choice: "))
    if choice==1:
        val=int(input("Enter a number: "))
        stack.append(val)
        print("Pushed",val)
    elif choice==2:
        if not stack:
            print("Stack is empty. Cannot pop an element.")
        else:
           print("Popped",stack.pop())
    elif choice==3:
        if not stack:
            print("Stack is empty.")
        else:
            print("top element is", stack[-1])
    elif choice==4:
        print("stack", stack)
    else:
        print("Invalid choice")'''

'''queue=[]
while True:
    print("\n 1.enqueue 2.dequeue 3.Peek 4.Display 5.Exit")
    choice=int(input("Enter your choice: "))
    if choice==1:
        val=int(input("Enter a number: "))
        queue.append(val)
        print("added",val)
    elif choice==2:
        if not queue:
            print("queue is empty. ")
        else:
           print("removed",queue.pop())
    elif choice==3:
        if not queue:
            print("queue is empty.")
        else:
            print("top")
    elif choice==4:
        print("queue",queue)
    else:
        print("Invalid choice")'''

