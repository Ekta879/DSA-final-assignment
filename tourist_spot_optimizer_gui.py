# tourist_spot_optimizer_gui.py

import tkinter as tk
from tkinter import messagebox

# Sample tourist spots data
spots = [
    {"name": "Museum", "fee": 500, "time": 2, "tags": ["history", "art"]},
    {"name": "National Park", "fee": 1000, "time": 5, "tags": ["nature", "adventure"]},
    {"name": "Temple Visit", "fee": 200, "time": 1, "tags": ["religion", "history"]},
    {"name": "Water Rafting", "fee": 1500, "time": 4, "tags": ["adventure"]},
    {"name": "Art Gallery", "fee": 300, "time": 2, "tags": ["art"]},
    {"name": "Botanical Garden", "fee": 400, "time": 3, "tags": ["nature"]},
]


def greedy_itinerary(budget, time_available, interest):
    itinerary = []
    total_cost = 0
    total_time = 0

    interest = interest.strip().lower()

    for spot in spots:
        tags = [t.lower() for t in spot["tags"]]

        if interest in tags:
            if total_cost + spot["fee"] <= budget and total_time + spot["time"] <= time_available:
                itinerary.append(spot)
                total_cost += spot["fee"]
                total_time += spot["time"]

    return itinerary, total_cost, total_time


def generate():
    try:
        budget = int(budget_entry.get().strip())
        time_available = int(time_entry.get().strip())
        interest = interest_entry.get().strip()

        if budget <= 0 or time_available <= 0:
            messagebox.showerror("Invalid Input", "Budget and time must be greater than 0.")
            return

        if not interest:
            messagebox.showerror("Invalid Input", "Please enter an interest tag (e.g., nature, art).")
            return

        itinerary, cost, time_used = greedy_itinerary(budget, time_available, interest)

        output.delete("1.0", tk.END)
        output.insert(tk.END, "Suggested Itinerary:\n")

        if itinerary:
            for s in itinerary:
                output.insert(
                    tk.END,
                    f"- {s['name']} (Fee: Rs. {s['fee']}, Time: {s['time']} hrs)\n"
                )
        else:
            output.insert(tk.END, "No suitable spots found for your interest within budget/time.\n")

        output.insert(tk.END, f"\nTotal Cost: Rs. {cost}")
        output.insert(tk.END, f"\nTotal Time Used: {time_used} hours")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers for budget and time.")


# --- UI ---
root = tk.Tk()
root.title("Tourist Spot Optimizer")

tk.Label(root, text="Budget (Rs):").pack()
budget_entry = tk.Entry(root)
budget_entry.pack()

tk.Label(root, text="Time Available (hours):").pack()
time_entry = tk.Entry(root)
time_entry.pack()

tk.Label(root, text="Interest Tag (history/art/nature/adventure/religion):").pack()
interest_entry = tk.Entry(root)
interest_entry.pack()

tk.Button(root, text="Generate Itinerary", command=generate).pack()

output = tk.Text(root, height=12, width=45)
output.pack()

root.mainloop()