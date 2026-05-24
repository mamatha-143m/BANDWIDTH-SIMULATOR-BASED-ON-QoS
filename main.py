# =========================================================
# ADVANCED BANDWIDTH SIMULATOR WITH QoS
# COMPLETE PROFESSIONAL PROJECT
# =========================================================

# INSTALL REQUIRED LIBRARIES:
# pip install matplotlib pandas numpy

import tkinter as tk
from tkinter import ttk, messagebox
import random
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from collections import deque

# =========================================================
# GLOBAL VARIABLES
# =========================================================

MAX_BANDWIDTH = 1000

traffic_data = []

# =========================================================
# QoS ALLOCATION
# =========================================================

def allocate_bandwidth(priority, bandwidth):

    if priority == "High":
        return bandwidth

    elif priority == "Medium":
        return bandwidth * 0.75

    else:
        return bandwidth * 0.50


# =========================================================
# MAIN APPLICATION
# =========================================================

class BandwidthSimulator:

    def __init__(self, root):

        self.root = root

        self.bandwidth_history = deque(maxlen=20)

        # =================================================
        # TITLE
        # =================================================

        title = tk.Label(
            root,
            text="Advanced Bandwidth Simulator with QoS",
            font=("Arial", 24, "bold"),
            bg="#f4f6f9",
            fg="#1e3c72"
        )

        title.pack(pady=15)

        # =================================================
        # INPUT SECTION
        # =================================================

        input_frame = tk.Frame(
            root,
            bg="white",
            bd=2,
            relief=tk.RIDGE
        )

        input_frame.pack(
            fill="x",
            padx=20,
            pady=10
        )

        # USERS

        tk.Label(
            input_frame,
            text="Users",
            font=("Arial", 12),
            bg="white"
        ).grid(row=0, column=0, padx=10, pady=10)

        self.users_entry = tk.Entry(
            input_frame,
            width=15
        )

        self.users_entry.grid(row=0, column=1)

        # TRAFFIC TYPE

        tk.Label(
            input_frame,
            text="Traffic Type",
            font=("Arial", 12),
            bg="white"
        ).grid(row=0, column=2, padx=10)

        self.traffic_box = ttk.Combobox(
            input_frame,
            values=[

                "Video Call",

                "Gaming",

                "YouTube",

                "Browsing",

                "Download",

                "Netflix",

                "Zoom Meeting",

                "Cloud Backup",

                "Online Class",

                "Instagram",

                "WhatsApp Call",

                "Facebook",

                "Software Update",

                "Torrent",

                "Music Streaming"
            ],
            width=22
        )

        self.traffic_box.grid(row=0, column=3)

        self.traffic_box.current(0)

        # BANDWIDTH

        tk.Label(
            input_frame,
            text="Bandwidth",
            font=("Arial", 12),
            bg="white"
        ).grid(row=0, column=4, padx=10)

        self.bandwidth_entry = tk.Entry(
            input_frame,
            width=15
        )

        self.bandwidth_entry.grid(row=0, column=5)

        # ADD BUTTON

        add_btn = tk.Button(
            input_frame,
            text="Add Traffic",
            bg="#1e3c72",
            fg="white",
            font=("Arial", 11, "bold"),
            command=self.add_traffic
        )

        add_btn.grid(row=0, column=6, padx=20)

        # =================================================
        # TABLE SECTION
        # =================================================

        table_frame = tk.Frame(root)

        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        columns = (

            "Users",

            "Traffic",

            "Priority",

            "Requested",

            "Allocated",

            "Delay",

            "Packet Loss"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=14
        )

        for col in columns:

            self.tree.heading(col, text=col)

            self.tree.column(
                col,
                width=160,
                anchor="center"
            )

        self.tree.pack(side=tk.LEFT)

        # SCROLLBAR

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        scrollbar.pack(
            side=tk.RIGHT,
            fill=tk.Y
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        # =================================================
        # STATISTICS SECTION
        # =================================================

        stats_frame = tk.Frame(
            root,
            bg="#f4f6f9"
        )

        stats_frame.pack(pady=10)

        self.total_users_label = tk.Label(
            stats_frame,
            text="Total Users: 0",
            font=("Arial", 14, "bold"),
            bg="#f4f6f9"
        )

        self.total_users_label.grid(
            row=0,
            column=0,
            padx=25
        )

        self.total_bandwidth_label = tk.Label(
            stats_frame,
            text="Bandwidth Usage: 0 Mbps",
            font=("Arial", 14, "bold"),
            bg="#f4f6f9"
        )

        self.total_bandwidth_label.grid(
            row=0,
            column=1,
            padx=25
        )

        self.congestion_label = tk.Label(
            stats_frame,
            text="Congestion: NORMAL",
            font=("Arial", 14, "bold"),
            fg="green",
            bg="#f4f6f9"
        )

        self.congestion_label.grid(
            row=0,
            column=2,
            padx=25
        )

        # =================================================
        # NETWORK STATUS
        # =================================================

        network_frame = tk.Frame(
            root,
            bg="white",
            bd=2,
            relief=tk.RIDGE
        )

        network_frame.pack(
            fill="x",
            padx=20,
            pady=10
        )

        self.network_status = tk.Label(
            network_frame,
            text="Network Status: Stable",
            font=("Arial", 13, "bold"),
            fg="blue",
            bg="white"
        )

        self.network_status.pack(pady=10)

        # =================================================
        # GRAPH SECTION
        # =================================================

        graph_frame = tk.Frame(root)

        graph_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        self.figure, self.ax = plt.subplots(
            figsize=(11, 4)
        )

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=graph_frame
        )

        self.canvas.get_tk_widget().pack()

        # =================================================
        # BUTTON SECTION
        # =================================================

        button_frame = tk.Frame(
            root,
            bg="#f4f6f9"
        )

        button_frame.pack(pady=15)

        # EXPORT CSV

        export_btn = tk.Button(
            button_frame,
            text="Export CSV",
            bg="green",
            fg="white",
            font=("Arial", 12, "bold"),
            command=self.export_csv
        )

        export_btn.grid(
            row=0,
            column=0,
            padx=20
        )

        # CLEAR DATA

        clear_btn = tk.Button(
            button_frame,
            text="Clear Data",
            bg="red",
            fg="white",
            font=("Arial", 12, "bold"),
            command=self.clear_data
        )

        clear_btn.grid(
            row=0,
            column=1,
            padx=20
        )

        # AUTO GENERATE

        auto_btn = tk.Button(
            button_frame,
            text="Auto Generate Traffic",
            bg="#ff9800",
            fg="white",
            font=("Arial", 12, "bold"),
            command=self.auto_generate_traffic
        )

        auto_btn.grid(
            row=0,
            column=2,
            padx=20
        )

        # DARK MODE BUTTON

        self.dark_mode = False

        dark_btn = tk.Button(
            button_frame,
            text="Toggle Dark Mode",
            bg="#333",
            fg="white",
            font=("Arial", 12, "bold"),
            command=self.toggle_dark_mode
        )

        dark_btn.grid(
            row=0,
            column=3,
            padx=20
        )

        # =================================================
        # INITIALIZE
        # =================================================

        self.process_data()

        self.real_time_update()

    # =====================================================
    # GET PRIORITY
    # =====================================================

    def get_priority(self, traffic_type):

        if traffic_type in [

            "Video Call",

            "Gaming",

            "Zoom Meeting",

            "Online Class",

            "WhatsApp Call"
        ]:
            return "High"

        elif traffic_type in [

            "YouTube",

            "Browsing",

            "Netflix",

            "Instagram",

            "Facebook",

            "Music Streaming"
        ]:
            return "Medium"

        else:
            return "Low"

    # =====================================================
    # ADD TRAFFIC
    # =====================================================

    def add_traffic(self):

        try:

            users = int(
                self.users_entry.get()
            )

            traffic_type = self.traffic_box.get()

            bandwidth = int(
                self.bandwidth_entry.get()
            )

        except:

            messagebox.showerror(
                "Error",
                "Please enter valid values"
            )

            return

        priority = self.get_priority(
            traffic_type
        )

        allocated = allocate_bandwidth(
            priority,
            bandwidth
        )

        delay = random.randint(10, 200)

        packet_loss = round(
            random.uniform(0, 5),
            2
        )

        traffic_data.append({

            "users": users,

            "traffic": traffic_type,

            "priority": priority,

            "requested": bandwidth,

            "allocated": allocated,

            "delay": delay,

            "packet_loss": packet_loss
        })

        self.process_data()

        self.users_entry.delete(0, tk.END)

        self.bandwidth_entry.delete(0, tk.END)

    # =====================================================
    # AUTO TRAFFIC GENERATION
    # =====================================================

    def auto_generate_traffic(self):

        traffic_types = [

            "Video Call",

            "Gaming",

            "YouTube",

            "Browsing",

            "Download",

            "Netflix",

            "Zoom Meeting",

            "Cloud Backup",

            "Online Class",

            "Instagram",

            "WhatsApp Call",

            "Facebook",

            "Software Update",

            "Torrent",

            "Music Streaming"
        ]

        users = random.randint(1, 50)

        traffic = random.choice(
            traffic_types
        )

        bandwidth = random.randint(
            50,
            300
        )

        priority = self.get_priority(
            traffic
        )

        allocated = allocate_bandwidth(
            priority,
            bandwidth
        )

        delay = random.randint(10, 200)

        packet_loss = round(
            random.uniform(0, 5),
            2
        )

        traffic_data.append({

            "users": users,

            "traffic": traffic,

            "priority": priority,

            "requested": bandwidth,

            "allocated": allocated,

            "delay": delay,

            "packet_loss": packet_loss
        })

        self.process_data()

    # =====================================================
    # PROCESS DATA
    # =====================================================

    def process_data(self):

        for row in self.tree.get_children():

            self.tree.delete(row)

        total_users = 0

        total_bandwidth = 0

        for item in traffic_data:

            total_users += item["users"]

            total_bandwidth += item["allocated"]

            self.tree.insert(
                "",
                tk.END,
                values=(

                    item["users"],

                    item["traffic"],

                    item["priority"],

                    f'{item["requested"]} Mbps',

                    f'{item["allocated"]:.2f} Mbps',

                    f'{item["delay"]} ms',

                    f'{item["packet_loss"]}%'
                )
            )

        self.total_users_label.config(
            text=f"Total Users: {total_users}"
        )

        self.total_bandwidth_label.config(
            text=f"Bandwidth Usage: {total_bandwidth:.2f} Mbps"
        )

        # CONGESTION DETECTION

        if total_bandwidth > MAX_BANDWIDTH * 0.80:

            self.congestion_label.config(
                text="Congestion: HIGH",
                fg="red"
            )

            self.network_status.config(
                text="Network Status: Congested",
                fg="red"
            )

        else:

            self.congestion_label.config(
                text="Congestion: NORMAL",
                fg="green"
            )

            self.network_status.config(
                text="Network Status: Stable",
                fg="blue"
            )

        self.bandwidth_history.append(
            total_bandwidth
        )

        self.update_graph()

    # =====================================================
    # UPDATE GRAPH
    # =====================================================

    def update_graph(self):

        self.ax.clear()

        self.ax.plot(

            list(self.bandwidth_history),

            marker='o'
        )

        self.ax.set_title(
            "Real-Time Bandwidth Usage"
        )

        self.ax.set_xlabel(
            "Time"
        )

        self.ax.set_ylabel(
            "Bandwidth (Mbps)"
        )

        self.canvas.draw()

    # =====================================================
    # REAL TIME UPDATE
    # =====================================================

    def real_time_update(self):

        if len(traffic_data) > 0:

            random_item = random.choice(
                traffic_data
            )

            fluctuation = random.randint(
                -20,
                30
            )

            random_item["allocated"] = max(

                0,

                random_item["allocated"] + fluctuation
            )

            self.process_data()

        self.root.after(
            3000,
            self.real_time_update
        )

    # =====================================================
    # EXPORT CSV
    # =====================================================

    def export_csv(self):

        if len(traffic_data) == 0:

            messagebox.showwarning(
                "Warning",
                "No data available"
            )

            return

        df = pd.DataFrame(
            traffic_data
        )

        df.to_csv(
            "traffic_report.csv",
            index=False
        )

        messagebox.showinfo(
            "Success",
            "CSV Exported Successfully"
        )

    # =====================================================
    # CLEAR DATA
    # =====================================================

    def clear_data(self):

        traffic_data.clear()

        self.process_data()

    # =====================================================
    # DARK MODE
    # =====================================================

    def toggle_dark_mode(self):

        if self.dark_mode is False:

            self.root.configure(bg="#222")

            self.dark_mode = True

        else:

            self.root.configure(bg="#f4f6f9")

            self.dark_mode = False


# =========================================================
# MAIN WINDOW
# =========================================================

root = tk.Tk()

root.title(
    "Advanced Bandwidth Simulator"
)

root.geometry("1500x920")

root.configure(bg="#f4f6f9")

# =========================================================
# SCROLLABLE WINDOW
# =========================================================

main_frame = tk.Frame(root)

main_frame.pack(
    fill=tk.BOTH,
    expand=1
)

canvas = tk.Canvas(
    main_frame,
    bg="#f4f6f9"
)

canvas.pack(
    side=tk.LEFT,
    fill=tk.BOTH,
    expand=1
)

scrollbar = ttk.Scrollbar(
    main_frame,
    orient=tk.VERTICAL,
    command=canvas.yview
)

scrollbar.pack(
    side=tk.RIGHT,
    fill=tk.Y
)

canvas.configure(
    yscrollcommand=scrollbar.set
)

canvas.bind(
    '<Configure>',
    lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)

# MOUSE WHEEL SUPPORT

canvas.bind_all(
    "<MouseWheel>",
    lambda event: canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )
)

second_frame = tk.Frame(
    canvas,
    bg="#f4f6f9"
)

canvas.create_window(
    (0, 0),
    window=second_frame,
    anchor="nw"
)

# =========================================================
# RUN APPLICATION
# =========================================================

app = BandwidthSimulator(
    second_frame
)

root.mainloop()