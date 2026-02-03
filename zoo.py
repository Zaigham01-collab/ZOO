total = 0
cart = {}
animals =  {
    "kittens" : 20000,
    "panda" : 120000,
    "goats" : 32000,
    "puppy" : 48000 
}
def bill():
    for item, qty in cart.items():
        price = animals[item]
        cost = price * qty
        global total
        total += cost
        print(f"{item} (x{qty}) = Rs{cost}")
print("welcome to online ZOO mart")
print("type the name of animal you want to buy and type done when you finish")

while True:
    print("available animals are,")
    for item, price in animals.items():
        print(f"{item.capitalize()} Rs{price}")
    choice = input("please enter animal you want to buy or done:").lower()
    if choice == "done":
        break
    if choice == "bill":
        bill()
        break
    if choice in animals:
        qty = input("enter quantity")
        if qty.isdigit():
            qty = int(qty)
            cart[choice] = cart.get(choice,0) + qty
            print("your choice is added in your cart. \n")
        else:
            print("invalid choice")
    else :
     print("product not found")
                
