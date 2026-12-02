tableStatus = [0] * 5

items = [
    "Pesto Pasta","Alfredo Pasta","Arrabbiata Pasta","Pink Sauce Pasta","Nutella Shake","Kitkat Shake",
    "Chocolate Shake","Golden Corn Pizza","Red Paprika Pizza","Cheeseburst Pizza","Dim Sums",
    "Spring Rolls","Hakka Noodles","Fried Rice"]

prices = [400,310,500,320,420,230,450,250,380,390,210,330,290,430]

quantities = [0] * len(items)

chefs = ["Chef Rahul","Chef Aman","Chef Neha","Chef Arjun"]

chefExperience = [8,6,10,5]

chefSpecialty = ["Italian & Pasta","Pizza & Fast Food","Chinese Cuisine","Shakes & Desserts"]

chefFamousFor = ["Alfredo Pasta","Cheeseburst Pizza","Hakka Noodles","Chocolate Shake"]

chefRating = [4.8,4.7,4.9,4.6]

selectedChef = -1

customization = ["No Onion","No Garlic","No Capsicum","No Green Chilli","No Cheese"]

removeIngredient = [False] * 5
addIngredient = [False] * 5

def showMenu():
    print("\n============= RESTAURANT MENU ============")
    for i in range(len(items)):
        print(str(i + 1) + ".",items[i],"- Rs.",prices[i])
    print(str(len(items) + 1) + ". Exit")

    print("===========================================")

def table_status():
    print("\n============== TABLE STATUS ===============")
    for i in range(5):
        if tableStatus[i] == 0:
            print("Table", i + 1, "- Available")
        else:
            print("Table", i + 1, "- Occupied")
    print("===========================================")
    table = int(input("Enter table number: "))
    if table >= 1 and table <= 5:
        if tableStatus[table - 1] == 0:
            tableStatus[table - 1] = 1
            print("Table",table,"booked successfully!")
        else:
            print("Sorry! Table",table,"is already occupied.")
            return 0
    else:
        print("Invalid table number!")
        return 0

    print("\n========== UPDATED TABLE STATUS ==========")

    for i in range(5):

        if tableStatus[i] == 0:
            print("Table", i + 1, "- Available")

        else:
            print("Table", i + 1, "- Occupied")

    print("===========================================")

    return table

def viewCart():

    print("\n================ YOUR CART ================")
    empty = True
    cartTotal = 0

    for i in range(len(items)):
        if quantities[i] > 0:
            empty = False
            amount = prices[i] * quantities[i]
            print(items[i],"\tQty:",quantities[i],"\tAmount: Rs.",amount)
            cartTotal = cartTotal + amount
    if empty:
        print("Your cart is empty!")
    else:
        print("-------------------------------------------")
        print("Cart Total = Rs.", cartTotal)
    print("===========================================")

def removeItem():
    print("\n========== REMOVE ITEM ==========")
    ordered = False
    print("\nItems currently in your cart:")
    for i in range(len(items)):
        if quantities[i] > 0:
            ordered = True
            print(i + 1,".",items[i],"- Quantity:",quantities[i])
    if not ordered:
        print("Your cart is empty!")
        return
    choice = int(input("Enter item number to remove: "))
    if choice >= 1 and choice <= len(items):
        if quantities[choice - 1] > 0:
            quantities[choice - 1] = 0
            print(items[choice - 1],"removed successfully!")
        else:
            print("This item is not in your cart!")
    else:
        print("Invalid item number!")

    print("\n========== CURRENT CART ==========")

    for i in range(len(items)):
         if quantities[i] > 0:
            print(i + 1,".",items[i],"- Quantity:",quantities[i])
    print("=================================")

def chooseChef():
    global selectedChef
    print("\n========== CHOOSE YOUR CHEF ==========")
    for i in range(4):
        print("\n", i + 1, ".", chefs[i])
        print("   Experience :",chefExperience[i],"Years")
        print("   Specialty  :",chefSpecialty[i])
        print("   Famous For :",chefFamousFor[i])
        print("   Rating     :",chefRating[i],"/5")
    print("\n5. Back")
    print("=======================================")

    choice = int(input("Choose your Chef: "))
    if choice >= 1 and choice <= 4:
        index = choice - 1
        print("\n=======================================")
        print("You selected",chefs[index])
        print("\nExperience :",chefExperience[index],"Years")
        print("Specialty  :",chefSpecialty[index])
        print("Famous For :",chefFamousFor[index])
        print("Rating     :",chefRating[index],"/5")

        print("\n",chefs[index],"recommends:")

        if index == 0:
            print("Pesto Pasta")
            print("Alfredo Pasta")
            print("Pink Sauce Pasta")

        elif index == 1:
            print("Golden Corn Pizza")
            print("Red Paprika Pizza")
            print("Cheeseburst Pizza")

        elif index == 2:
            print("Hakka Noodles")
            print("Spring Rolls")
            print("Fried Rice")

        elif index == 3:
            print("Nutella Shake")
            print("Kitkat Shake")
            print("Chocolate Shake")

        print("\nDo you want to continue with",chefs[index],"?")
        print("1. Yes")
        print("2. Choose another Chef")
        confirm = int(input("Enter your choice: "))

        if confirm == 1:
            selectedChef = index
            print("\n",chefs[index],"has been assigned to your order!")

        elif confirm == 2:
            print("\nPlease choose another Chef.")
            chooseChef()

        else:
            print("\nInvalid choice!")

    elif choice == 5:

        print("\nReturning to Customer Menu...")

    else:
      print("\nInvalid Chef choice!")

def place_order():
    while True:
        showMenu()
        choiceInput = input("Enter your choice (1-" + str(len(items) + 1) + "): ")
        if not choiceInput.isdigit():
            print("Invalid choice! Please enter a number from 1 to " + str(len(items) + 1) + ".")
            continue

        choice = int(choiceInput)
        if choice >= 1 and choice <= len(items):
            quantity = int(input("Enter quantity: "))
            if quantity > 0:
                quantities[choice - 1] = (quantities[choice - 1]+ quantity)

                with open("order_history.txt", "a") as file:
                    file.write(items[choice - 1] + "," + str(quantity) + "\n")
              
                print(items[choice - 1],"added successfully!")
            else:
                print("Invalid quantity!")
        elif choice == len(items) + 1:
            print("Ordering completed...")
            break
        else:
            print("Invalid choice! Please try again.")
        more = input("Do you want to order more? (yes/no): ")
        if more.lower() != "yes":
            break

def customizeOrder():
    print("\n========== CUSTOMIZE YOUR ORDER ==========")
    print("\n1. Add Ingredients")
    print("2. Remove Ingredients")
    print("3. Done")
    action = int(input("Enter your choice: "))
    if action == 3:
        return
    if action != 1 and action != 2:
        print("Invalid choice!")
        return
    print("\nCommon Ingredients:")
    print("1. Onion")
    print("2. Garlic")
    print("3. Capsicum")
    print("4. Green Chilli")
    print("5. Cheese")
    print("6. Done")
    while True:
        choice = int(input("\nEnter choice: "))
        if choice >= 1 and choice <= 5:
            if action == 1:
                addIngredient[choice - 1] = True
                print(customization[choice - 1][3:],"added to your special request.")
            else:
                removeIngredient[choice - 1] = True
                print("No",customization[choice - 1][3:],"added to your special request.")
        elif choice == 6:
            break
        else:
            print("Invalid choice!")

    print("\n========================================")
    print("       YOUR SPECIAL REQUEST")
    print("========================================")
    anyCustomization = False
    for i in range(5):
        if addIngredient[i]:
            print("+", customization[i][3:])
            anyCustomization = True
        if removeIngredient[i]:
            print("X", customization[i])
            anyCustomization = True

    if anyCustomization == False:
        print("No customization selected.")
    print("========================================")

def generateBill():
    global selectedChef
    print("\n========== CUSTOMER DETAILS ==========")
    name = input("Enter Customer Name: ")
    phoneNo = input("Enter Phone Number: ")
    table = table_status()
    if table == 0:
        print("\nBill cannot be generated!")
        return
    print("\n========================================")
    print("             RESTAURANT BILL")
    print("========================================")

    print("Customer :",name)
    print("Phone No :",phoneNo)
    print("Table No :",table)
    if selectedChef != -1:
        print("Chef Assigned :",chefs[selectedChef])
        print("Specialty     :",chefSpecialty[selectedChef])
    else:
        print("Chef Assigned : Not Selected")
    print("----------------------------------------")

    total = 0
    for i in range(len(items)):
        if quantities[i] > 0:
            amount = (prices[i]* quantities[i])
            print(items[i]," x ",quantities[i],"   Rs.", amount)
            total = total + amount
   
    if total >= 1000:
        discount = total * 10 // 100
    elif total >= 500:
        discount = total * 5 // 100
    else:
        discount = 0
    finalAmount = total - discount

    print("----------------------------------------")
    print("Total          : Rs.",total)
    print("Discount       : Rs.",discount)
    print("Final Amount   : Rs.",finalAmount)

    print("----------------------------------------")
    print("\nSelect Payment Mode:")
    print("1. Cash")
    print("2. UPI")
    print("3. Card")


    paymentChoice = int(input("Enter choice: "))
    if paymentChoice == 1:
        paymentMethod = "Cash"
        payment = int(input("Enter Cash Amount: Rs."))
        if payment >= finalAmount:
            print("Payment Successful!")
            print("Change         : Rs.",payment - finalAmount)
        else:
            print("Insufficient Payment!")
            return
    elif paymentChoice == 2:
        paymentMethod = "UPI"
        print("UPI Payment Successful!")
    elif paymentChoice == 3:
        paymentMethod = "Card"
        print("Card Payment Successful!")
    else:
        print("Invalid Payment Method!")
        return
    print("Payment Mode   :",paymentMethod)

    for i in range(len(quantities)):
        quantities[i] = 0
    print("Cart cleared successfully!")
    print("========================================")
    print("        THANK YOU FOR VISITING!")
    print("========================================")

# ============================================================
#                     ADMIN FUNCTIONS
# ============================================================


# -------------------- ADD FOOD ITEM --------------------------

def adminAddFood():
    print("\n========== ADD FOOD ITEM ==========")
    foodName = input("Enter new food item name: ")

    if foodName.strip() == "":
        print("Food name cannot be empty!")
        return
    if not foodName.replace(" ", "").isalpha():
        print("Invalid food name! Please enter characters only.")
        return
    for i in range(len(items)):
        if items[i].lower() == foodName.lower():
            print("This food item already exists!")
            return

    priceInput = input("Enter price of food item: Rs.")

    if not priceInput.isdigit():
        print("Invalid price! Please enter an integer value only.")
        return
    price = int(priceInput)
    if price <= 0:
        print("Invalid price!")
        return

    items.append(foodName)
    prices.append(price)
    quantities.append(0)
    print("\n", foodName,"added successfully!")
    print("Price: Rs.",price)

def adminRemoveFood():
    print("\n========== REMOVE FOOD ITEM ==========")
    if len(items) == 0:
        print("No food items available!")
        return
    for i in range(len(items)):
        print(i + 1, ".",items[i],"- Rs.",prices[i])

    choice = int(input("\nEnter item number to remove: "))
    if choice >= 1 and choice <= len(items):
        index = choice - 1
        foodName = items[index]
        items.pop(index)
        prices.pop(index)
        quantities.pop(index)
        print("\n",foodName,"removed successfully from menu!")
    else:
        print("Invalid item number!")

def adminUpdatePrice():
    print("\n========== UPDATE FOOD PRICE ==========")
    for i in range(len(items)):
        print(i + 1,".",items[i],"- Current Price: Rs.",prices[i])
    choice = int(input("\nEnter item number: "))
    if choice >= 1 and choice <= len(items):
        index = choice - 1
        priceInput = input("Enter new price: Rs.")
        if not priceInput.isdigit():
            print("Invalid price! Please enter an integer value only.")
            return

        newPrice = int(priceInput)
        if newPrice <= 0:
            print("Invalid price!")
            return
        prices[index] = newPrice
        print("\nPrice of",items[index],"updated successfully!")
        print("New Price: Rs.",newPrice)
    else:
        print("Invalid item number!")

def adminViewMenu():
    print("\n========== CURRENT RESTAURANT MENU ==========")
    for i in range(len(items)):
        print(i + 1,".",items[i],"- Rs.",prices[i])
    print("=============================================")

def adminViewOrders():
    print("\n========== CURRENT CUSTOMER ORDERS ==========")
    ordered = False
    total = 0
    for i in range(len(items)):
        if quantities[i] > 0:
            ordered = True
            amount = prices[i] * quantities[i]
            print(items[i],"- Quantity:",quantities[i],"- Amount: Rs.",amount)
            total = total + amount

    if ordered == False:
        print("No food items have been ordered.")
    else:
        print("---------------------------------------------")
        print("Current Order Total: Rs.", total)
    print("=============================================")

def mostOrderedFood():

    print("\n========== MOST ORDERED FOOD ==========")

    orderCount = [0] * len(items)

    try:
        with open("order_history.txt", "r") as file:

            for line in file:

                data = line.strip().split(",")

                foodName = data[0]
                quantity = int(data[1])

                for i in range(len(items)):

                    if items[i] == foodName:

                        orderCount[i] = orderCount[i] + quantity

    except FileNotFoundError:

        print("No order history found.")
        return

    highestQuantity = 0
    highestIndex = -1

    for i in range(len(items)):

        if orderCount[i] > highestQuantity:

            highestQuantity = orderCount[i]
            highestIndex = i

    if highestIndex == -1:

        print("No food has been ordered yet.")

    else:

        print("Most Ordered Food :", items[highestIndex])
        print("Total Quantity    :", highestQuantity)
        print("Price             : Rs.", prices[highestIndex])

    print("=====================================")

    print("=====================================")

def adminMenu():
    while True:
        print("\n")
        print("*********************************************")
        print("              ADMIN MENU")
        print("*********************************************")

        print("1. Add Food Item")
        print("2. Remove Food Item")
        print("3. Update Food Price")
        print("4. View Current Menu")
        print("5. View Current Orders")
        print("6. Most Ordered Food")
        print("7. Back to Main Menu")

        print("*********************************************")

        choice = int(input("Enter Admin choice: "))
        if choice == 1:
            adminAddFood()
        elif choice == 2:
            adminRemoveFood()
        elif choice == 3:
            adminUpdatePrice()
        elif choice == 4:
            adminViewMenu()
        elif choice == 5:
            adminViewOrders()
        elif choice == 6:
            mostOrderedFood()
        elif choice == 7:
            print("\nReturning to Main Menu...")
            break
        else:
            print("\nInvalid Admin choice!")

def mainMenu():
    print("*********************************************")
    print("        WELCOME TO OUR RESTAURANT")
    print("*********************************************")

    while True:
        print("\n=============== MAIN MENU ===============")
        print("1. Show Restaurant Menu")
        print("2. Choose Your Chef")
        print("3. Place Order")
        print("4. Customize Your Order")
        print("5. View Cart")
        print("6. Remove Item")
        print("7. Generate Bill")
        print("8. Admin")
        print("9. Exit")
        print("===========================================")

        option = int(input("Enter your choice: "))
        if option == 1:
            showMenu()
        elif option == 2:
            chooseChef()
        elif option == 3:
            place_order()
        elif option == 4:
            customizeOrder()
        elif option == 5:
            viewCart()
        elif option == 6:
            removeItem()
        elif option == 7:
            generateBill()
        elif option == 8:
            adminMenu()
        elif option == 9:
            print("\nThank you for visiting!")
            print("Have a nice day!")
            break
        else:
            print("\nInvalid choice! Try again.")

mainMenu()
