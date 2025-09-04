# 📝 Task 1: Grocery List Manager
'''
def add_groceries(grocery_list, items):
  for item in items:
        grocery_list.append(item)

groceries = []
add_groceries(groceries, "Tomato", "Bread", "Milk")

print(groceries)
'''
  

def add_groceries(grocery_list, *items):
    for item in items:
        grocery_list.append(item)

groceries = []

add_groceries(groceries, "Tomato", "Bread", "Milk")
print(groceries)  

