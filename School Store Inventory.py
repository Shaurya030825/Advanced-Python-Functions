items=["Pencil", "Eraser", "Glue", "Sharpener", "Book"]
items_count=[12,0,8,4,10]
inventory={item:count for item, count in zip(items, items_count)}

in_stock_items= {item for item in items if inventory[item]>0}
print("Items that are in stock are:", in_stock_items)

chosen_item= input("What do you want to buy: ")

if chosen_item not in inventory or inventory[chosen_item]==0:
    print(chosen_item, "is not in stock! Stopping the checkert.")
    exit()

prices=[10,15,20,40,5]
markup= int(input("Enter the markup amount to add to every price: "))

marked_up_price= list(map(lambda p:p+markup, prices))
print("Marked up prices:", marked_up_price)

item_index= items.index(chosen_item)
chosen_price= marked_up_price   [item_index]
print("Price of ", chosen_item, "after markup", chosen_price)

inventory[chosen_item]= inventory[chosen_item]-1
print(chosen_item,"Purchased! Remaining stock:", inventory[chosen_item])

print("")
print("====SCHOOL STORE INVENTORY CHECKER====")
print("Item bought:", chosen_item)
print("Price paid:", chosen_price)
print("Updated Inventory:", inventory)
print("================================================")