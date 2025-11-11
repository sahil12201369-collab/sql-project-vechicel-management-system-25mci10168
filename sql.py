import customtkinter as ctk
from tkinter import ttk, messagebox
import mysql.connector
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ---------- DATABASE CONNECTION ----------
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",           # change to your MySQL username
        password="Sahil@1234",   # change to your MySQL password
        database="VehicleManagementDB"
    )

# ---------- MAIN CLASS ----------
class VehicleApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🚗 Vehicle Management System")
        self.root.geometry("1200x700")
        ctk.set_appearance_mode("dark")  # dark/light system/appearance_mode
        ctk.set_default_color_theme("blue")

        self.setup_ui()
        self.show_vehicles()
        self.display_chart()

    # ---------- UI LAYOUT ----------
    def setup_ui(self):
        title = ctk.CTkLabel(self.root, text="🚗 Vehicle Management System Dashboard", font=("Arial", 24, "bold"))
        title.pack(pady=15)

        # Input Frame
        form = ctk.CTkFrame(self.root, corner_radius=15)
        form.pack(fill="x", padx=20, pady=10)

        labels = ["Reg. No", "Model", "Manufacturer", "Year", "Type", "Status"]
        self.entries = {}

        for i, label in enumerate(labels):
            ctk.CTkLabel(form, text=label, font=("Arial", 14)).grid(row=0, column=i, padx=8, pady=8)
            entry = ctk.CTkEntry(form, width=140)
            entry.grid(row=1, column=i, padx=8, pady=8)
            self.entries[label] = entry

        # Buttons
        btn_frame = ctk.CTkFrame(self.root)
        btn_frame.pack(fill="x", padx=20, pady=5)

        ctk.CTkButton(btn_frame, text="Add Vehicle", command=self.add_vehicle, fg_color="green").pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="Update Vehicle", command=self.update_vehicle, fg_color="orange").pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="Delete Vehicle", command=self.delete_vehicle, fg_color="red").pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="Search", command=self.search_vehicle, fg_color="blue").pack(side="right", padx=10)
        ctk.CTkButton(btn_frame, text="Refresh", command=self.show_vehicles, fg_color="gray").pack(side="right", padx=10)

        # Data Table
        self.tree = ttk.Treeview(self.root, columns=("ID", "Reg", "Model", "Manu", "Year", "Type", "Status"), show="headings", height=12)
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=140, anchor="center")
        self.tree.pack(fill="both", expand=True, padx=20, pady=10)
        self.tree.bind("<ButtonRelease-1>", self.select_row)

        # Chart Frame
        self.chart_frame = ctk.CTkFrame(self.root)
        self.chart_frame.pack(fill="both", expand=True, padx=20, pady=10)

    # ---------- CRUD OPERATIONS ----------
    def add_vehicle(self):
        vals = [e.get() for e in self.entries.values()]
        if not all(vals[:5]):  # all except status
            messagebox.showerror("Error", "Please fill all fields!")
            return

        db = connect_db()
        cursor = db.cursor()
        cursor.execute("""
            INSERT INTO Vehicles (registration_number, model, manufacturer, year, type, status)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, tuple(vals))
        db.commit()
        db.close()
        messagebox.showinfo("Success", "Vehicle Added!")
        self.show_vehicles()
        self.display_chart()

    def show_vehicles(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        db = connect_db()
        cursor = db.cursor()
        cursor.execute("SELECT vehicle_id, registration_number, model, manufacturer, year, type, status FROM Vehicles")
        for data in cursor.fetchall():
            self.tree.insert("", "end", values=data)
        db.close()

    def select_row(self, event):
        item = self.tree.focus()
        if item:
            data = self.tree.item(item)["values"]
            keys = list(self.entries.keys())
            for i in range(6):
                self.entries[keys[i]].delete(0, "end")
                self.entries[keys[i]].insert(0, data[i + 1] if i < 6 else data[i])

    def update_vehicle(self):
        item = self.tree.focus()
        if not item:
            messagebox.showerror("Error", "Select a vehicle to update!")
            return

        vid = self.tree.item(item)["values"][0]
        vals = [e.get() for e in self.entries.values()]
        db = connect_db()
        cursor = db.cursor()
        cursor.execute("""
            UPDATE Vehicles
            SET registration_number=%s, model=%s, manufacturer=%s, year=%s, type=%s, status=%s
            WHERE vehicle_id=%s
        """, (*vals, vid))
        db.commit()
        db.close()
        messagebox.showinfo("Updated", "Vehicle updated successfully!")
        self.show_vehicles()
        self.display_chart()

    def delete_vehicle(self):
        item = self.tree.focus()
        if not item:
            messagebox.showerror("Error", "Select a vehicle to delete!")
            return

        vid = self.tree.item(item)["values"][0]
        db = connect_db()
        cursor = db.cursor()
        cursor.execute("DELETE FROM Vehicles WHERE vehicle_id=%s", (vid,))
        db.commit()
        db.close()
        messagebox.showinfo("Deleted", "Vehicle deleted successfully!")
        self.show_vehicles()
        self.display_chart()

    def search_vehicle(self):
        reg = self.entries["Reg. No"].get()
        if not reg:
            messagebox.showerror("Error", "Enter Registration No. to search!")
            return

        for row in self.tree.get_children():
            self.tree.delete(row)

        db = connect_db()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM Vehicles WHERE registration_number LIKE %s", (f"%{reg}%",))
        results = cursor.fetchall()
        db.close()

        if results:
            for data in results:
                self.tree.insert("", "end", values=data)
        else:
            messagebox.showinfo("No Results", "No matching vehicle found.")

    # ---------- VISUALIZATION ----------
    def display_chart(self):
        for widget in self.chart_frame.winfo_children():
            widget.destroy()

        db = connect_db()
        cursor = db.cursor()
        cursor.execute("SELECT type, COUNT(*) FROM Vehicles GROUP BY type")
        data = cursor.fetchall()
        db.close()

        if data:
            types = [d[0] for d in data]
            counts = [d[1] for d in data]
            fig, ax = plt.subplots(figsize=(5, 3))
            ax.pie(counts, labels=types, autopct="%1.1f%%", startangle=140)
            ax.set_title("Vehicle Type Distribution")

            canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(expand=True)

# ---------- MAIN ----------
if __name__ == "__main__":
    root = ctk.CTk()
    app = VehicleApp(root)
    root.mainloop()
