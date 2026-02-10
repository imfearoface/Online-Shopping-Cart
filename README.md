# 🛒 Online Shopping Cart (Python OOP Project)

This project is a command-line shopping cart application built in Python using object-oriented programming principles. It allows users to add items, remove items, modify quantities, view item descriptions, and calculate total cost.

The program demonstrates class design, encapsulation, list management, and user interaction through a menu-driven interface.

---

## 📦 Features

- Add items to the shopping cart  
- Remove items from the cart  
- Modify item quantities  
- View item descriptions  
- View total items and total cost  
- Menu-driven user interface  
- Object-oriented design with multiple classes  

---

## 🧱 Classes Used

### ItemToPurchase
Represents an individual item in the cart.

Attributes:
- item_name  
- item_price  
- item_quantity  
- item_description  

Methods:
- print_item_cost()  
- print_item_description()  

---

### ShoppingCart
Manages all cart operations.

Attributes:
- customer_name  
- current_date  
- cart_items (list)  

Methods:
- add_item()  
- remove_item()  
- modify_item()  
- get_num_items_in_cart()  
- get_cost_of_cart()  
- print_total()  
- print_descriptions()  

---

## ▶️ How to Run

Make sure you have Python 3 installed.

Run the program:

python shopping_cart.py

(Replace with your actual filename if different)

---

## 📋 Program Flow

1. User enters customer name and date  
2. Menu is displayed  
3. User selects actions:
   - Add item  
   - Remove item  
   - Change quantity  
   - View descriptions  
   - View cart total  
4. Program continues until user quits  

---

## 💡 Example Menu

MENU  
a - Add item to cart  
r - Remove item from cart  
c - Change item quantity  
i - Output items' descriptions  
o - Output shopping cart  
q - Quit  

---

## 🎯 Concepts Demonstrated

- Object-Oriented Programming (OOP)  
- Classes and instances  
- Encapsulation  
- Lists of objects  
- Input handling  
- Loops and conditionals  

---

## 🚧 Possible Improvements

- Input validation for price and quantity  
- Save/load cart from file  
- Graphical interface (GUI)  
- Support for multiple carts  
- Tax and discount calculations  

---

## 📚 Educational Purpose

This project was built to practice Python OOP concepts and menu-driven program design.

---

## ⚠️ Disclaimer

This program is for learning and educational use.

