# tourist_spot_optimizer_gui.py

import tkinter as tk
from tkinter import messagebox

# --- Sample tourist spots data ---
spots = [
    {"name": "Botanical Garden", "fee": 400, "time": 2.5, "tags": ["nature"]},
    {"name": "National Park Hike", "fee": 1000, "time": 5.0, "tags": ["nature", "adventure"]},
    {"name": "River Rafting", "fee": 1500, "time": 4.0, "tags": ["adventure"]},
    {"name": "Museum Tour", "fee": 500, "time": 2.0, "tags": ["culture"]},
    {"name": "Heritage Walk", "fee": 300, "time": 1.5, "tags": ["culture"]},
    {"name": "Temple Visit", "fee": 200, "time": 1.0, "tags": ["culture"]},
    {"name": "Viewpoint Sunrise", "fee": 150, "time": 2.0, "tags": ["nature"]},
]


def plan_itinerary(time_available, budget, interest):
    """
    Greedy plan: add matching-interest spots in the given order
    while staying within budget and time.
    """
    interest = interest.strip().lower()
    itinerary = []
    total_cost = 0.0
    total_time = 0.0

    for spot in spots:
        tags = [t.lower() for t in spot["tags"]]
        if interest in tags:
            if total_cost + spot["fee"] <= budget and total_time + spot["time"] <= time_available:
                itinerary.append(spot)
                total_cost += spot["fee"]
                total_time += spot["time"]

    # Show result in the output box
    output.delete("1.0", tk.END)
    output.insert(tk.END, "Suggested Plan:\n\n")

    if not itinerary:
        output.insert(tk.END, "No suitable spots found within your time and budget.\n")
        output.insert(tk.END, f"\nTime Available: {time_available} hrs")
        output.insert(tk.END, f"\nBudget: Rs. {budget}")
        output.insert(tk.END, f"\nInterest: {interest}")
        return

    for s in itinerary:
        output.insert(
            tk.END,
            f"- {s['name']}  |  Fee: Rs. {s['fee']}  |  Time: {s['time']} hrs\n"
        )

    output.insert(tk.END, f"\nTotal Cost: Rs. {total_cost}")
    output.insert(tk.END, f"\nTotal Time Used: {total_time} hours")


def get_user_input():
    try:
        time_available = float(time_entry.get().strip())
        budget = float(budget_entry.get().strip())
        interest = interest_entry.get().strip().lower()

        if time_available <= 0 or budget <= 0:
            messagebox.showerror("Error", "Time and budget must be greater than 0.")
            return

        if interest not in ["nature", "culture", "adventure"]:
            messagebox.showerror("Error", "Interest must be: nature / culture / adventure")
            return

        plan_itinerary(time_available, budget, interest)

    except ValueError:
        messagebox.showerror("Error", "Invalid input. Please enter numbers for time and budget.")


# --- UI ---
root = tk.Tk()
root.title("Tourist Spot Optimizer")

tk.Label(root, text="Time Available (hours)").pack()
time_entry = tk.Entry(root)
time_entry.pack()

tk.Label(root, text="Maximum Budget (Rs)").pack()
budget_entry = tk.Entry(root)
budget_entry.pack()

tk.Label(root, text="Interest (nature/culture/adventure)").pack()
interest_entry = tk.Entry(root)
interest_entry.pack()

tk.Button(root, text="Generate Plan", command=get_user_input).pack()

output = tk.Text(root, height=12, width=60)
output.pack()

root.mainloop()