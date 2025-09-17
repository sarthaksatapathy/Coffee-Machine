import json
import os
import tkinter as tk
from tkinter import messagebox

DATA_FILE = "coffee_data.json"

# ---------- Persistent Data Handling ---------- #
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"water": 300, "milk": 200, "coffee": 100, "profit": 0.0}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


# ---------- Core Classes ---------- #
class MenuItem:
    def __init__(self, name, water, milk, coffee, cost):
        self.name = name
        self.ingredients = {"water": water, "milk": milk, "coffee": coffee}
        self.cost = cost


class Menu:
    def __init__(self):
        self.items = [
            MenuItem("Espresso", 50, 0, 18, 1.5),
            MenuItem("Latte", 200, 150, 24, 2.5),
            MenuItem("Cappuccino", 250, 100, 24, 3.0),
        ]

    def get_item(self, name):
        for item in self.items:
            if item.name.lower() == name.lower():
                return item
        return None


class CoffeeMaker:
    def __init__(self, data):
        self.resources = {
            "water": data["water"],
            "milk": data["milk"],
            "coffee": data["coffee"],
        }

    def is_sufficient(self, ingredients):
        for item, amount in ingredients.items():
            if self.resources[item] < amount:
                return False, item
        return True, None

    def make_coffee(self, ingredients):
        for item, amount in ingredients.items():
            self.resources[item] -= amount


class MoneyMachine:
    def __init__(self, data):
        self.profit = data["profit"]

    def process_payment(self, amount):
        # In GUI we skip coin input and simulate payment:
        return True  # Always assume payment successful for demo
    def add_profit(self, amount):
        self.profit += amount



class CoffeeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Coffee Machine")
        self.menu = Menu()
        data = load_data()
        self.maker = CoffeeMaker(data)
        self.money = MoneyMachine(data)

        self.status_label = tk.Label(root, text=self.report_text(), font=("Arial", 12))
        self.status_label.pack(pady=10)

        for item in self.menu.items:
            btn = tk.Button(root, text=f"{item.name} (${item.cost})",
                            command=lambda d=item: self.order_drink(d))
            btn.pack(fill="x", padx=20, pady=5)

        tk.Button(root, text="Report", command=self.show_report).pack(pady=5)
        tk.Button(root, text="Save & Exit", command=self.save_and_exit).pack(pady=10)

    def report_text(self):
        return (f"Water: {self.maker.resources['water']}ml | "
                f"Milk: {self.maker.resources['milk']}ml | "
                f"Coffee: {self.maker.resources['coffee']}g | "
                f"Profit: ${self.money.profit:.2f}")

    def order_drink(self, drink):
        ok, lacking = self.maker.is_sufficient(drink.ingredients)
        if not ok:
            messagebox.showwarning("Out of Stock", f"Not enough {lacking}.")
            return
        # Payment simulation
        self.maker.make_coffee(drink.ingredients)
        self.money.add_profit(drink.cost)
        self.status_label.config(text=self.report_text())
        messagebox.showinfo("Enjoy!", f"Here is your {drink.name} ☕")

    def show_report(self):
        messagebox.showinfo("Report", self.report_text())

    def save_and_exit(self):
        save_data({
            "water": self.maker.resources["water"],
            "milk": self.maker.resources["milk"],
            "coffee": self.maker.resources["coffee"],
            "profit": self.money.profit
        })
        self.root.destroy()



if __name__ == "__main__":
    root = tk.Tk()
    app = CoffeeApp(root)
    root.mainloop()
