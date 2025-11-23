import tkinter as tk
from tkinter import messagebox, simpledialog

class CarSaleApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Car Sale Application")

        self.cars = []  # List of car dictionaries

        # Input fields
        tk.Label(root, text="Make").grid(row=0, column=0)
        self.make_entry = tk.Entry(root)
        self.make_entry.grid(row=0, column=1)

        tk.Label(root, text="Model").grid(row=1, column=0)
        self.model_entry = tk.Entry(root)
        self.model_entry.grid(row=1, column=1)

        tk.Label(root, text="Year").grid(row=2, column=0)
        self.year_entry = tk.Entry(root)
        self.year_entry.grid(row=2, column=1)

        tk.Label(root, text="Price").grid(row=3, column=0)
        self.price_entry = tk.Entry(root)
        self.price_entry.grid(row=3, column=1)

        # Buttons
        tk.Button(root, text="Add Car", command=self.add_car).grid(row=4, column=0, columnspan=2, pady=5)
        tk.Button(root, text="Remove Selected", command=self.remove_car).grid(row=5, column=0, columnspan=2)
        tk.Button(root, text="Search", command=self.search_car).grid(row=6, column=0, columnspan=2, pady=5)
        tk.Button(root, text="Show All", command=self.display_cars).grid(row=7, column=0, columnspan=2)

        # Car list display
        self.car_listbox = tk.Listbox(root, width=50)
        self.car_listbox.grid(row=0, column=2, rowspan=8, padx=10, pady=5)

    def add_car(self):
        make = self.make_entry.get()
        model = self.model_entry.get()
        year = self.year_entry.get()
        price = self.price_entry.get()

        if not (make and model and year and price):
            messagebox.showwarning("Input Error", "Please fill all fields.")
            return

        car = {"make": make, "model": model, "year": year, "price": price}
        self.cars.append(car)
        self.display_cars()
        self.clear_inputs()

    def remove_car(self):
        selection = self.car_listbox.curselection()
        if not selection:
            messagebox.showwarning("Selection Error", "Please select a car to remove.")
            return
        index = selection[0]
        del self.cars[index]
        self.display_cars()

    def search_car(self):
        term = simpledialog.askstring("Search", "Enter make or model to search:")
        if not term:
            return
        results = [car for car in self.cars if term.lower() in car["make"].lower() or term.lower() in car["model"].lower()]
        self.display_cars(results)

    def display_cars(self, car_list=None):
        self.car_listbox.delete(0, tk.END)
        for car in car_list or self.cars:
            display = f'{car["year"]} {car["make"]} {car["model"]} - ${car["price"]}'
            self.car_listbox.insert(tk.END, display)

    def clear_inputs(self):
        self.make_entry.delete(0, tk.END)
        self.model_entry.delete(0, tk.END)
        self.year_entry.delete(0, tk.END)
        self.price_entry.delete(0, tk.END)

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = CarSaleApp(root)
    root.mainloop()