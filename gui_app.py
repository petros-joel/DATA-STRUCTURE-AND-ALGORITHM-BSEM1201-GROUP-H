"""
DCOMP320 - Data Structures and Algorithms
Central desktop interface for the existing group project.

Place this file in the project root, alongside the folders:
Stack, Tower_Of_Hanoi, Binary_Tree, Huffman_Coding, Graph_Algorithms.

Run: python gui_app.py
"""

import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
import sys
import io
import contextlib

ROOT = Path(__file__).resolve().parent

# Import the algorithms from the original project folders.
for folder in ("Stack", "Tower_Of_Hanoi", "Binary_Tree",
               "Huffman_Coding", "Graph_Algorithms"):
    sys.path.insert(0, str(ROOT / folder))

from stack_implementation import Stack
from tower_of_hanoi import tower_of_hanoi

# The original tree file prints its traversals when imported. Suppress that
# terminal output while still reusing its original tree and traversal functions.
with contextlib.redirect_stdout(io.StringIO()):
    from tree_traversals import root as binary_tree_root, preorder, inorder, postorder, levelorder

from huffman_coding import build_huffman_tree, generate_codes
from graph_algorithms import graph1, graph2, dijkstra, get_path, prim


def capture_prints(function, *args):
    """Run an existing print-based algorithm and return its printed output."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        function(*args)
    return buffer.getvalue().strip()


class DSAProjectApp(tk.Tk):
    BG = "#f3f6fb"
    NAV = "#14243a"
    NAV_ACTIVE = "#1f6feb"
    WHITE = "#ffffff"
    TEXT = "#18283d"
    MUTED = "#63748a"
    BLUE = "#1f6feb"
    LIGHT_BLUE = "#eaf2ff"
    BORDER = "#e1e8f0"

    def __init__(self):
        super().__init__()
        self.title("DCOMP320 | Data Structures and Algorithms")
        self.geometry("1200x780")
        self.minsize(1000, 680)
        self.configure(bg=self.BG)

        self.stack = Stack()
        self.active_page = None
        self.nav_buttons = {}

        self._configure_styles()
        self._build_shell()
        self.show_page("Dashboard")

    def _configure_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TButton", font=("Segoe UI", 10), padding=(12, 8))
        style.configure("Primary.TButton", background=self.BLUE, foreground="white",
                        font=("Segoe UI", 10, "bold"), padding=(14, 9))
        style.map("Primary.TButton",
                  background=[("active", "#1558bd")],
                  foreground=[("active", "white")])
        style.configure("TEntry", padding=8, font=("Segoe UI", 10))
        style.configure("TCombobox", padding=7, font=("Segoe UI", 10))
        style.configure("Treeview", font=("Segoe UI", 10), rowheight=28)
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))

    def _build_shell(self):
        self.sidebar = tk.Frame(self, bg=self.NAV, width=255)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        brand = tk.Frame(self.sidebar, bg=self.NAV)
        brand.pack(fill="x", padx=22, pady=(25, 28))
        tk.Label(brand, text="DCOMP320", bg=self.NAV, fg="#78aaff",
                 font=("Segoe UI", 12, "bold")).pack(anchor="w")
        tk.Label(brand, text="DSA PROJECT", bg=self.NAV, fg="white",
                 font=("Segoe UI", 18, "bold")).pack(anchor="w", pady=(4, 0))
        tk.Label(brand, text="Data Structures & Algorithms", bg=self.NAV,
                 fg="#aebdd0", font=("Segoe UI", 8)).pack(anchor="w", pady=(3, 0))

        tk.Label(self.sidebar, text="MAIN MENU", bg=self.NAV, fg="#8194ad",
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=22, pady=(0, 9))

        menu = [
            ("Dashboard", "⌂"),
            ("Stack", "▤"),
            ("Tower of Hanoi", "◉"),
            ("Binary Tree", "⑂"),
            ("Huffman Coding", "⌁"),
            ("Graph Algorithms", "◇"),
        ]
        for name, symbol in menu:
            button = tk.Button(
                self.sidebar, text=f"  {symbol}     {name}", anchor="w",
                command=lambda page=name: self.show_page(page),
                bg=self.NAV, fg="#dce6f3", activebackground=self.NAV_ACTIVE,
                activeforeground="white", relief="flat", bd=0,
                font=("Segoe UI", 10), padx=15, pady=12, cursor="hand2"
            )
            button.pack(fill="x", padx=12, pady=2)
            self.nav_buttons[name] = button

        tk.Frame(self.sidebar, bg="#30435c", height=1).pack(fill="x", padx=20, pady=(22, 12))
        tk.Label(self.sidebar, text="GROUP PROJECT", bg=self.NAV, fg="#8194ad",
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=22)
        tk.Label(self.sidebar, text="Five algorithm components\nOne integrated interface",
                 bg=self.NAV, fg="#c1cede", justify="left",
                 font=("Segoe UI", 9)).pack(anchor="w", padx=22, pady=8)

        self.main_area = tk.Frame(self, bg=self.BG)
        self.main_area.pack(side="left", fill="both", expand=True)

        self.topbar = tk.Frame(self.main_area, bg=self.WHITE, height=64,
                               highlightbackground=self.BORDER, highlightthickness=1)
        self.topbar.pack(fill="x")
        self.topbar.pack_propagate(False)
        self.page_title = tk.Label(self.topbar, text="Dashboard", bg=self.WHITE,
                                   fg=self.TEXT, font=("Segoe UI", 16, "bold"))
        self.page_title.pack(side="left", padx=26)
        tk.Label(self.topbar, text="DCOMP320  •  Group Project",
                 bg=self.WHITE, fg=self.MUTED, font=("Segoe UI", 9)).pack(side="right", padx=26)

        # Scrollable page area: keeps all dashboard cards and module content
        # reachable even when the application window is shorter than the page.
        self.content_canvas = tk.Canvas(
            self.main_area, bg=self.BG, highlightthickness=0, bd=0
        )
        self.content_scrollbar = ttk.Scrollbar(
            self.main_area, orient="vertical", command=self.content_canvas.yview
        )
        self.content_canvas.configure(yscrollcommand=self.content_scrollbar.set)
        self.content_scrollbar.pack(side="right", fill="y")
        self.content_canvas.pack(side="left", fill="both", expand=True)

        self.content = tk.Frame(self.content_canvas, bg=self.BG)
        self.content_window = self.content_canvas.create_window(
            (28, 24), window=self.content, anchor="nw"
        )

        def update_scroll_region(_event=None):
            self.content_canvas.configure(
                scrollregion=self.content_canvas.bbox("all")
            )
            # Keep the inner page the same width as the visible canvas,
            # leaving the same left/right padding as the original layout.
            available_width = max(self.content_canvas.winfo_width() - 56, 300)
            self.content_canvas.itemconfigure(
                self.content_window, width=available_width
            )

        self.content.bind("<Configure>", update_scroll_region)
        self.content_canvas.bind("<Configure>", update_scroll_region)

        def mousewheel(event):
            if event.delta:
                self.content_canvas.yview_scroll(
                    int(-1 * (event.delta / 120)), "units"
                )

        self.content_canvas.bind_all("<MouseWheel>", mousewheel)

    def show_page(self, name):
        for child in self.content.winfo_children():
            child.destroy()
        self.active_page = name
        self.page_title.config(text=name)
        for page, button in self.nav_buttons.items():
            active = page == name
            button.config(bg=self.NAV_ACTIVE if active else self.NAV,
                          fg="white" if active else "#dce6f3")
        getattr(self, "page_" + name.lower().replace(" ", "_"))()

    def heading(self, title, description):
        tk.Label(self.content, text=title, bg=self.BG, fg=self.TEXT,
                 font=("Segoe UI", 21, "bold")).pack(anchor="w")
        tk.Label(self.content, text=description, bg=self.BG, fg=self.MUTED,
                 font=("Segoe UI", 10)).pack(anchor="w", pady=(5, 18))

    def card(self, parent, title, description, command, accent=None):
        frame = tk.Frame(parent, bg=self.WHITE, highlightbackground=self.BORDER,
                         highlightthickness=1, cursor="hand2", height=150)
        frame.bind("<Button-1>", lambda _e: command())
        frame.grid_propagate(False)
        tk.Frame(frame, bg=accent or self.BLUE, height=4).pack(fill="x")
        inner = tk.Frame(frame, bg=self.WHITE)
        inner.pack(fill="both", expand=True, padx=17, pady=15)
        title_label = tk.Label(inner, text=title, bg=self.WHITE, fg=self.TEXT,
                               font=("Segoe UI", 14, "bold"))
        title_label.pack(anchor="w")
        desc_label = tk.Label(inner, text=description, bg=self.WHITE, fg=self.MUTED,
                              font=("Segoe UI", 10), justify="left", wraplength=360)
        desc_label.pack(anchor="w", pady=(7, 13))
        link = tk.Label(inner, text="Open section  →", bg=self.WHITE, fg=self.BLUE,
                        font=("Segoe UI", 10, "bold"))
        link.pack(anchor="w")
        for widget in (inner, title_label, desc_label, link):
            widget.bind("<Button-1>", lambda _e: command())
        return frame

    def panel(self, parent=None):
        parent = parent or self.content
        return tk.Frame(parent, bg=self.WHITE, highlightbackground=self.BORDER,
                        highlightthickness=1)

    def text_output(self, parent, height=12, width=None):
        wrapper = tk.Frame(parent, bg=self.WHITE)
        wrapper.pack(fill="both", expand=True, pady=(12, 0))
        box = tk.Text(wrapper, height=height, width=width, wrap="word",
                      font=("Consolas", 10), bg="#f7f9fc", fg="#243447",
                      relief="flat", padx=14, pady=12)
        scroll = ttk.Scrollbar(wrapper, orient="vertical", command=box.yview)
        box.configure(yscrollcommand=scroll.set)
        box.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        return box

    @staticmethod
    def set_output(widget, text):
        widget.configure(state="normal")
        widget.delete("1.0", "end")
        widget.insert("1.0", text)
        widget.configure(state="disabled")

    def page_dashboard(self):
        self.heading("Project Dashboard",
                     "A central interface for accessing and demonstrating all five project components.")
        summary = tk.Frame(self.content, bg=self.BG)
        summary.pack(fill="x", pady=(0, 18))
        for title, value, note in [
            ("PROJECT COMPONENTS", "05", "Integrated modules"),
            ("TREE NODES", "31", "Complete binary tree"),
            ("GRAPH EXAMPLES", "02", "Lecturer's weighted graphs"),
        ]:
            tile = self.panel(summary)
            tile.pack(side="left", fill="x", expand=True, padx=(0, 12))
            tk.Label(tile, text=title, bg=self.WHITE, fg=self.MUTED,
                     font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=16, pady=(13, 2))
            tk.Label(tile, text=value, bg=self.WHITE, fg=self.BLUE,
                     font=("Segoe UI", 22, "bold")).pack(anchor="w", padx=16)
            tk.Label(tile, text=note, bg=self.WHITE, fg=self.MUTED,
                     font=("Segoe UI", 9)).pack(anchor="w", padx=16, pady=(0, 13))

        tk.Label(self.content, text="PROJECT MODULES", bg=self.BG, fg=self.MUTED,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(2, 10))
        grid = tk.Frame(self.content, bg=self.BG)
        grid.pack(fill="both", expand=True)
        modules = [
            ("Stack", "LIFO structure: push, pop, peek and display items.", "#1f6feb"),
            ("Tower of Hanoi", "Recursive disk-moving solution and move count.", "#8b5cf6"),
            ("Binary Tree", "Visualise the 31-node tree and run four traversals.", "#0f9d78"),
            ("Huffman Coding", "Build a Huffman tree and generate prefix codes.", "#d97706"),
            ("Graph Algorithms", "Calculate shortest paths and minimum spanning trees.", "#db5364"),
        ]
        for index, (title, desc, color) in enumerate(modules):
            r, c = divmod(index, 2)
            card = self.card(grid, title, desc, lambda p=title: self.show_page(p), color)
            card.grid(row=r, column=c, sticky="nsew", padx=(0, 12), pady=(0, 12))
            grid.grid_columnconfigure(c, weight=1)
            grid.grid_rowconfigure(r, weight=1, minsize=150)

    # STACK: uses Stack class from Stack/stack_implementation.py
    def page_stack(self):
        self.heading("Stack Operations", "Uses the project's Stack class. Stack follows LIFO: Last In, First Out.")
        panel = self.panel()
        panel.pack(fill="both", expand=True)
        controls = tk.Frame(panel, bg=self.WHITE)
        controls.pack(fill="x", padx=18, pady=18)
        tk.Label(controls, text="Enter item", bg=self.WHITE, fg=self.TEXT,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        row = tk.Frame(controls, bg=self.WHITE)
        row.pack(fill="x", pady=(6, 0))
        self.stack_entry = ttk.Entry(row)
        self.stack_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))
        ttk.Button(row, text="Push", style="Primary.TButton",
                   command=self.stack_push).pack(side="left", padx=3)
        ttk.Button(row, text="Pop", command=self.stack_pop).pack(side="left", padx=3)
        ttk.Button(row, text="Peek", command=self.stack_peek).pack(side="left", padx=3)
        ttk.Button(row, text="Display", command=self.stack_display).pack(side="left", padx=3)
        ttk.Button(row, text="Check Empty", command=self.stack_empty).pack(side="left", padx=3)
        self.stack_output = self.text_output(panel, 15)
        self.stack_display()

    def stack_push(self):
        item = self.stack_entry.get().strip()
        if not item:
            messagebox.showwarning("Input required", "Enter an item before pressing Push.")
            return
        message = capture_prints(self.stack.push, item)
        self.stack_entry.delete(0, "end")
        self.stack_display(message)

    def stack_pop(self):
        if self.stack.is_empty():
            self.stack_display("Stack is empty. Nothing to remove.")
            return
        message = capture_prints(self.stack.pop)
        self.stack_display(message)

    def stack_peek(self):
        if self.stack.is_empty():
            self.stack_display("Stack is empty.")
        else:
            self.stack_display(capture_prints(self.stack.peek))

    def stack_empty(self):
        self.stack_display("The stack is empty." if self.stack.is_empty()
                           else "The stack is not empty.")

    def stack_display(self, note=""):
        lines = ["STACK VIEW — TOP TO BOTTOM", "-" * 34]
        if self.stack.is_empty():
            lines.append("(empty)")
        else:
            lines.extend(f"↑  {item}" for item in reversed(self.stack.items))
        lines.extend(["", f"Number of items: {len(self.stack.items)}"])
        if note:
            lines.extend(["", note])
        self.set_output(self.stack_output, "\n".join(lines))

    # TOWER OF HANOI: visual, step-by-step demonstration using the
    # project's original recursive tower_of_hanoi() function.
    def page_tower_of_hanoi(self):
        self.heading(
            "Tower of Hanoi",
            "Watch each disk move between rods A, B and C. Step through the recursive solution."
        )

        controls = tk.Frame(self.content, bg=self.BG)
        controls.pack(fill="x", pady=(0, 12))

        tk.Label(controls, text="Number of disks:", bg=self.BG, fg=self.TEXT,
                 font=("Segoe UI", 10, "bold")).pack(side="left")
        self.hanoi_disks = ttk.Spinbox(controls, from_=1, to=6, width=6)
        self.hanoi_disks.set("3")
        self.hanoi_disks.pack(side="left", padx=(8, 14))

        ttk.Button(controls, text="Create puzzle", style="Primary.TButton",
                   command=self.solve_hanoi).pack(side="left", padx=3)
        ttk.Button(controls, text="◀ Previous", command=self.hanoi_previous).pack(side="left", padx=3)
        ttk.Button(controls, text="Next move ▶", command=self.hanoi_next).pack(side="left", padx=3)
        ttk.Button(controls, text="Auto play", command=self.hanoi_autoplay).pack(side="left", padx=3)
        ttk.Button(controls, text="Pause", command=self.hanoi_pause).pack(side="left", padx=3)
        ttk.Button(controls, text="Reset", command=self.hanoi_reset).pack(side="left", padx=3)

        visual = self.panel()
        visual.pack(fill="both", expand=True, pady=(0, 12))

        top = tk.Frame(visual, bg=self.WHITE)
        top.pack(fill="x", padx=16, pady=(12, 4))
        self.hanoi_status = tk.Label(
            top, text="Move 0 of 7", bg=self.WHITE, fg=self.BLUE,
            font=("Segoe UI", 12, "bold")
        )
        self.hanoi_status.pack(side="left")
        self.hanoi_counter = tk.Label(
            top, text="Minimum moves: 7", bg=self.WHITE, fg=self.MUTED,
            font=("Segoe UI", 10)
        )
        self.hanoi_counter.pack(side="right")

        self.hanoi_canvas = tk.Canvas(
            visual, height=330, bg="#f7f9fc", highlightthickness=0
        )
        self.hanoi_canvas.pack(fill="both", expand=True, padx=12, pady=8)
        self.hanoi_canvas.bind("<Configure>", lambda _e: self.draw_hanoi())

        explanation = self.panel()
        explanation.pack(fill="x", pady=(0, 10))
        tk.Label(explanation, text="WHAT IS HAPPENING?", bg=self.WHITE,
                 fg=self.TEXT, font=("Segoe UI", 9, "bold")).pack(
                     anchor="w", padx=15, pady=(12, 3)
                 )
        self.hanoi_explanation = tk.Label(
            explanation,
            text="All disks begin on rod A. The goal is to move the complete tower to rod C.",
            bg=self.WHITE, fg=self.MUTED, justify="left", anchor="w",
            font=("Segoe UI", 10), wraplength=900
        )
        self.hanoi_explanation.pack(fill="x", padx=15, pady=(0, 12))

        steps_panel = self.panel()
        steps_panel.pack(fill="both", expand=True)
        tk.Label(steps_panel, text="MOVE-BY-MOVE SOLUTION", bg=self.WHITE,
                 fg=self.TEXT, font=("Segoe UI", 9, "bold")).pack(
                     anchor="w", padx=15, pady=(12, 3)
                 )
        self.hanoi_output = self.text_output(steps_panel, 7)
        self.solve_hanoi()

    def _make_hanoi_moves(self, disks):
        # Use the existing project function and capture its printed move sequence.
        printed = capture_prints(tower_of_hanoi, disks, "A", "B", "C")
        moves = []
        for line in printed.splitlines():
            # Expected original format: Move disk 1 from A to C
            parts = line.strip().split()
            if len(parts) == 7 and parts[0] == "Move" and parts[1] == "disk":
                moves.append((int(parts[2]), parts[4], parts[6]))
        return moves

    def solve_hanoi(self):
        self.hanoi_pause()
        try:
            disks = int(self.hanoi_disks.get())
            if not 1 <= disks <= 6:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid input", "Choose between 1 and 6 disks.")
            return

        self.hanoi_disk_count = disks
        self.hanoi_moves = self._make_hanoi_moves(disks)
        self.hanoi_step = 0
        self.hanoi_rods = {
            "A": list(range(disks, 0, -1)),
            "B": [],
            "C": []
        }
        self.hanoi_move_after_id = None
        self.hanoi_update_output()
        self.draw_hanoi()

    def _hanoi_state_at(self, step):
        rods = {"A": list(range(self.hanoi_disk_count, 0, -1)), "B": [], "C": []}
        for disk, source, destination in self.hanoi_moves[:step]:
            if disk in rods[source]:
                rods[source].remove(disk)
                rods[destination].append(disk)
        return rods

    def draw_hanoi(self):
        if not hasattr(self, "hanoi_canvas") or not hasattr(self, "hanoi_disk_count"):
            return
        canvas = self.hanoi_canvas
        canvas.delete("all")
        width = max(canvas.winfo_width(), 620)
        height = max(canvas.winfo_height(), 300)
        baseline = height - 48
        rod_x = [width * 0.2, width * 0.5, width * 0.8]
        rod_names = ["A", "B", "C"]
        colors = {
            1: "#e74c3c", 2: "#f1c40f", 3: "#27ae60",
            4: "#3498db", 5: "#9b59b6", 6: "#e67e22"
        }

        # Ground and rods
        canvas.create_line(width * 0.07, baseline, width * 0.93, baseline,
                           fill="#34495e", width=4)
        for x, name in zip(rod_x, rod_names):
            canvas.create_line(x, baseline, x, 35, fill="#687789", width=5)
            canvas.create_text(x, baseline + 22, text=f"ROD {name}",
                               fill="#243447", font=("Segoe UI", 10, "bold"))

        rods = self._hanoi_state_at(self.hanoi_step)
        max_disk_width = min(width * 0.23, 190)
        disk_height = min(24, max(16, 190 / self.hanoi_disk_count))
        for rod_index, name in enumerate(rod_names):
            x = rod_x[rod_index]
            for level, disk in enumerate(rods[name]):
                disk_width = max_disk_width * disk / self.hanoi_disk_count
                y_bottom = baseline - level * disk_height
                y_top = y_bottom - disk_height + 2
                canvas.create_rectangle(
                    x - disk_width / 2, y_top,
                    x + disk_width / 2, y_bottom - 2,
                    fill=colors.get(disk, "#7f8c8d"),
                    outline="#263445", width=1
                )
                canvas.create_text(
                    x, (y_top + y_bottom - 2) / 2,
                    text=str(disk), fill="white",
                    font=("Segoe UI", 9, "bold")
                )

        if self.hanoi_step == 0:
            message = "Starting arrangement: every disk is stacked on rod A."
        elif self.hanoi_step == len(self.hanoi_moves):
            message = "Completed! The entire tower has been moved from rod A to rod C."
        else:
            disk, source, destination = self.hanoi_moves[self.hanoi_step - 1]
            message = f"Last move: disk {disk} moved from rod {source} to rod {destination}."
        canvas.create_text(
            width / 2, 12, text=message, fill="#34495e",
            font=("Segoe UI", 10, "bold")
        )

        self.hanoi_status.config(
            text=f"Move {self.hanoi_step} of {len(self.hanoi_moves)}"
        )
        self.hanoi_counter.config(
            text=f"Minimum moves: {2 ** self.hanoi_disk_count - 1}"
        )

    def hanoi_update_output(self):
        lines = ["RECURSIVE MOVE SEQUENCE", "-" * 35]
        if not self.hanoi_moves:
            lines.append("No moves.")
        for index, (disk, source, destination) in enumerate(self.hanoi_moves, start=1):
            marker = "  ◀ CURRENT" if index == self.hanoi_step else ""
            lines.append(f"{index:>2}. Move disk {disk} from {source} to {destination}{marker}")
        self.set_output(self.hanoi_output, "\n".join(lines))

        if self.hanoi_step == 0:
            explanation = (
                "Start: all disks are stacked on rod A, largest at the bottom and smallest at the top. "
                "The aim is to move the whole tower to rod C. Rod B is used temporarily."
            )
        elif self.hanoi_step == len(self.hanoi_moves):
            explanation = (
                "Finished! All disks are now on rod C in the original order. "
                "The solution used the minimum number of moves."
            )
        else:
            disk, source, destination = self.hanoi_moves[self.hanoi_step - 1]
            explanation = (
                f"Move {self.hanoi_step}: move disk {disk} from rod {source} to rod {destination}. "
                "Only the top disk of a rod can be moved, and a larger disk must never be placed "
                "on top of a smaller disk."
            )
        self.hanoi_explanation.config(text=explanation)

    def hanoi_next(self):
        self.hanoi_pause()
        if self.hanoi_step < len(self.hanoi_moves):
            self.hanoi_step += 1
            self.hanoi_update_output()
            self.draw_hanoi()

    def hanoi_previous(self):
        self.hanoi_pause()
        if self.hanoi_step > 0:
            self.hanoi_step -= 1
            self.hanoi_update_output()
            self.draw_hanoi()

    def hanoi_reset(self):
        self.hanoi_pause()
        self.hanoi_step = 0
        self.hanoi_update_output()
        self.draw_hanoi()

    def hanoi_autoplay(self):
        if self.hanoi_step >= len(self.hanoi_moves):
            self.hanoi_reset()
        self.hanoi_pause()
        self._hanoi_play_next()

    def _hanoi_play_next(self):
        if self.hanoi_step < len(self.hanoi_moves):
            self.hanoi_step += 1
            self.hanoi_update_output()
            self.draw_hanoi()
            self.hanoi_move_after_id = self.after(850, self._hanoi_play_next)
        else:
            self.hanoi_move_after_id = None

    def hanoi_pause(self):
        after_id = getattr(self, "hanoi_move_after_id", None)
        if after_id is not None:
            try:
                self.after_cancel(after_id)
            except tk.TclError:
                pass
            self.hanoi_move_after_id = None

    # BINARY TREE: guided traversal demonstration
    def page_binary_tree(self):
        self.heading(
            "Binary Tree Traversals",
            "Choose a traversal, see the visiting order on the tree, and read the simple rule."
        )
        controls = tk.Frame(self.content, bg=self.BG)
        controls.pack(fill="x", pady=(0, 10))
        self.tree_choice = ttk.Combobox(
            controls, state="readonly", width=18,
            values=("Pre-order", "In-order", "Post-order", "Level-order")
        )
        self.tree_choice.set("Pre-order")
        self.tree_choice.pack(side="left")
        ttk.Button(controls, text="Show traversal", style="Primary.TButton",
                   command=self.run_tree).pack(side="left", padx=8)

        self.tree_rule = tk.Label(
            self.content, text="", bg="#eaf2ff", fg="#174a8b",
            font=("Segoe UI", 10, "bold"), anchor="w", justify="left",
            padx=14, pady=10, wraplength=950
        )
        self.tree_rule.pack(fill="x", pady=(0, 10))

        panel = self.panel()
        panel.pack(fill="both", expand=True)
        tk.Label(panel, text="TREE VISIT ORDER  (numbers show which node is visited first, second, third...)",
                 bg=self.WHITE, fg=self.TEXT, font=("Segoe UI", 9, "bold")).pack(
                     anchor="w", padx=14, pady=(12, 0))
        self.tree_canvas = tk.Canvas(panel, bg="#f7f9fc", height=390, highlightthickness=0)
        self.tree_canvas.pack(fill="both", expand=True, padx=10, pady=8)
        self.tree_canvas.bind("<Configure>", lambda _e: self.draw_tree())
        self.tree_output = self.text_output(panel, 4)
        self.draw_tree()
        self.run_tree()

    def _tree_visit_order(self):
        choice = self.tree_choice.get()
        function = {
            "Pre-order": preorder,
            "In-order": inorder,
            "Post-order": postorder,
            "Level-order": levelorder,
        }[choice]
        raw = capture_prints(function, binary_tree_root)
        return [int(value) for value in raw.split()]

    def draw_tree(self):
        if not hasattr(self, "tree_canvas"):
            return
        canvas = self.tree_canvas
        canvas.delete("all")
        width = max(canvas.winfo_width(), 760)
        positions = {}
        order = getattr(self, "tree_order", list(range(1, 32)))
        rank = {node: index + 1 for index, node in enumerate(order)}
        for depth in range(5):
            count = 2 ** depth
            for offset in range(count):
                node_number = count + offset
                positions[node_number] = ((offset + 0.5) * width / count,
                                          30 + depth * 68)
        for parent in range(1, 16):
            x1, y1 = positions[parent]
            for child in (parent * 2, parent * 2 + 1):
                x2, y2 = positions[child]
                canvas.create_line(x1, y1 + 15, x2, y2 - 15,
                                   fill="#9aabc0", width=1.5)
        for number, (x, y) in positions.items():
            canvas.create_oval(x - 17, y - 17, x + 17, y + 17,
                               fill="#1f6feb", outline="")
            canvas.create_text(x, y, text=str(rank.get(number, "")),
                               fill="white", font=("Segoe UI", 8, "bold"))
            canvas.create_text(x, y + 25, text=f"Node {number}",
                               fill="#40536b", font=("Segoe UI", 7))
        canvas.create_text(12, 12, anchor="nw",
                           text="Circle number = visit order",
                           fill="#63748a", font=("Segoe UI", 8))

    def run_tree(self):
        choice = self.tree_choice.get()
        rules = {
            "Pre-order": "PRE-ORDER: Root → Left → Right. Visit the parent first, then its left subtree, then its right subtree.",
            "In-order": "IN-ORDER: Left → Root → Right. Visit the left subtree, then the parent, then the right subtree.",
            "Post-order": "POST-ORDER: Left → Right → Root. Visit both child subtrees before visiting the parent.",
            "Level-order": "LEVEL-ORDER: Top to bottom, left to right. Visit every node on one level before moving to the next."
        }
        self.tree_order = self._tree_visit_order()
        self.tree_rule.config(text=rules[choice])
        self.set_output(
            self.tree_output,
            f"{choice.upper()} VISIT SEQUENCE\\n" + "  →  ".join(map(str, self.tree_order))
        )
        self.draw_tree()

    # HUFFMAN: visual tree and beginner-friendly explanation
    def page_huffman_coding(self):
        self.heading(
            "Huffman Coding",
            "See how character frequencies become short binary codes. Frequent characters get shorter codes."
        )
        controls = tk.Frame(self.content, bg=self.BG)
        controls.pack(fill="x", pady=(0, 10))
        ttk.Button(controls, text="Build Huffman tree", style="Primary.TButton",
                   command=self.run_huffman).pack(side="left")
        self.huffman_rule = tk.Label(
            self.content,
            text="Rule: repeatedly combine the two lowest frequencies. Left branch = 0; right branch = 1.",
            bg="#fff5df", fg="#80520b", font=("Segoe UI", 10, "bold"),
            anchor="w", justify="left", padx=14, pady=10, wraplength=950
        )
        self.huffman_rule.pack(fill="x", pady=(0, 10))
        panel = self.panel()
        panel.pack(fill="both", expand=True)
        tk.Label(panel, text="HUFFMAN TREE  (edge labels are the bits)",
                 bg=self.WHITE, fg=self.TEXT, font=("Segoe UI", 9, "bold")).pack(
                     anchor="w", padx=14, pady=(12, 0))
        self.huffman_canvas = tk.Canvas(panel, bg="#f7f9fc", height=310, highlightthickness=0)
        self.huffman_canvas.pack(fill="both", expand=True, padx=10, pady=8)
        self.huffman_output = self.text_output(panel, 8)
        self.run_huffman()

    def _draw_huffman_node(self, node, x, y, spread, depth=0):
        if node is None:
            return
        canvas = self.huffman_canvas
        if node.symbol is not None:
            label = f"{node.symbol}\\n{node.frequency}"
            fill = "#16845b"
        else:
            label = str(node.frequency)
            fill = "#1f6feb"
        canvas.create_oval(x-24, y-20, x+24, y+20, fill=fill, outline="")
        canvas.create_text(x, y, text=label, fill="white",
                           font=("Segoe UI", 9, "bold"))
        next_y = y + 62
        if node.left is not None:
            lx = x - spread
            canvas.create_line(x, y+20, lx, next_y-20, fill="#64748b", width=2)
            canvas.create_text((x+lx)/2-8, (y+next_y)/2-7, text="0",
                               fill="#16845b", font=("Segoe UI", 9, "bold"))
            self._draw_huffman_node(node.left, lx, next_y, spread/2, depth+1)
        if node.right is not None:
            rx = x + spread
            canvas.create_line(x, y+20, rx, next_y-20, fill="#64748b", width=2)
            canvas.create_text((x+rx)/2+8, (y+next_y)/2-7, text="1",
                               fill="#d97706", font=("Segoe UI", 9, "bold"))
            self._draw_huffman_node(node.right, rx, next_y, spread/2, depth+1)

    def _huffman_merge_steps(self, node):
        """Return the actual internal-node combinations in bottom-up order."""
        steps = []

        def label(item):
            return item.symbol if item.symbol is not None else f"node({item.frequency})"

        def visit(item):
            if item is None or item.symbol is not None:
                return
            visit(item.left)
            visit(item.right)
            steps.append(
                f"{label(item.left)} ({item.left.frequency}) + "
                f"{label(item.right)} ({item.right.frequency}) = "
                f"{item.frequency}"
            )

        visit(node)
        return steps

    def run_huffman(self):
        symbols = ["a", "b", "c", "d", "e"]
        frequencies = [2, 4, 8, 16, 16]
        self.huffman_root = build_huffman_tree(symbols, frequencies)
        codes = generate_codes(self.huffman_root)

        # Draw the complete tree again when the user builds it.
        self.huffman_canvas.delete("all")
        canvas_width = max(self.huffman_canvas.winfo_width(), 760)
        self._draw_huffman_node(
            self.huffman_root, canvas_width / 2, 35, canvas_width / 5
        )

        lines = [
            "1. FREQUENCIES AND FINAL HUFFMAN CODES",
            "=" * 66,
            f"{'Symbol':<10}{'Frequency':>12}{'Code':>14}{'Code length':>15}{'Bits':>10}",
            "-" * 66
        ]

        total_bits = 0
        for symbol, frequency in zip(symbols, frequencies):
            code = codes[symbol]
            code_length = len(code)
            bits = frequency * code_length
            total_bits += bits
            lines.append(
                f"{symbol:<10}{frequency:>12}{code:>14}{code_length:>15}{bits:>10}"
            )

        lines.extend([
            "-" * 66,
            f"{'TOTAL':<51}{total_bits:>10} bits",
            "",
            "2. HOW THE HUFFMAN TREE IS BUILT",
            "=" * 66,
        ])

        merge_steps = self._huffman_merge_steps(self.huffman_root)
        for index, step in enumerate(merge_steps, start=1):
            lines.append(f"Step {index}: {step}")

        lines.extend([
            "",
            "3. HOW WE GET THE FINAL 96 BITS",
            "=" * 66,
        ])
        calculation_parts = []
        for symbol, frequency in zip(symbols, frequencies):
            code_length = len(codes[symbol])
            calculation_parts.append(f"{frequency} × {code_length}")
        lines.append("Frequency × code length for each symbol:")
        lines.append(" + ".join(calculation_parts))
        lines.append("= " + " + ".join(
            str(frequency * len(codes[symbol]))
            for symbol, frequency in zip(symbols, frequencies)
        ))
        lines.append(f"= {total_bits} bits")

        lines.extend([
            "",
            "PRESENTATION EXPLANATION",
            "-" * 66,
            "• Frequency tells us how many times each symbol appears.",
            "• A symbol's code length is the number of binary digits in its code.",
            "• Multiply frequency by code length to get that symbol's bit total.",
            "• Add all symbol bit totals to get the complete encoded length.",
            f"• Therefore, the final encoded length for this example is {total_bits} bits."
        ])

        self.set_output(self.huffman_output, "\n".join(lines))

    # GRAPH: simple visual graph with selectable algorithm and plain-language result
    def page_graph_algorithms(self):
        self.heading("Graph Algorithms", "Choose a graph and algorithm. Red edges show the answer.")
        controls = tk.Frame(self.content, bg=self.BG)
        controls.pack(fill="x", pady=(0, 10))
        tk.Label(controls, text="Graph:", bg=self.BG, fg=self.TEXT).pack(side="left")
        self.graph_choice = ttk.Combobox(controls, state="readonly", width=18,
                                         values=("Graph 1 (A to L)", "Graph 2 (A to J)"))
        self.graph_choice.set("Graph 1 (A to L)")
        self.graph_choice.pack(side="left", padx=7)
        tk.Label(controls, text="Algorithm:", bg=self.BG, fg=self.TEXT).pack(side="left", padx=(10, 0))
        self.graph_algorithm = ttk.Combobox(
            controls, state="readonly", width=25,
            values=("Dijkstra - Shortest Path", "Prim - Minimum Spanning Tree"))
        self.graph_algorithm.set("Dijkstra - Shortest Path")
        self.graph_algorithm.pack(side="left", padx=7)
        ttk.Button(controls, text="Show result", style="Primary.TButton",
                   command=self.run_graph).pack(side="left", padx=5)
        self.graph_rule = tk.Label(self.content, text="", bg="#eaf2ff", fg="#174a8b",
                                   font=("Segoe UI", 10, "bold"), anchor="w",
                                   justify="left", padx=14, pady=10, wraplength=950)
        self.graph_rule.pack(fill="x", pady=(0, 10))
        panel = self.panel()
        panel.pack(fill="both", expand=True)
        tk.Label(panel, text="WEIGHTED GRAPH  (numbers on lines are weights)",
                 bg=self.WHITE, fg=self.TEXT, font=("Segoe UI", 9, "bold")).pack(
                     anchor="w", padx=14, pady=(12, 0))
        self.graph_canvas = tk.Canvas(panel, bg="#f7f9fc", height=350, highlightthickness=0)
        self.graph_canvas.pack(fill="both", expand=True, padx=10, pady=8)
        self.graph_output = self.text_output(panel, 10)
        self.run_graph()

    def draw_graph(self, graph, highlighted_edges):
        import math
        canvas = self.graph_canvas
        canvas.delete("all")
        width = max(canvas.winfo_width(), 760)
        height = max(canvas.winfo_height(), 330)
        vertices = list(graph.keys())
        cx, cy = width / 2, height / 2
        radius = min(width * 0.38, height * 0.39)
        positions = {}
        for i, vertex in enumerate(vertices):
            angle = -math.pi / 2 + 2 * math.pi * i / len(vertices)
            positions[vertex] = (cx + radius * math.cos(angle), cy + radius * math.sin(angle))
        selected_edges = {frozenset(edge) for edge in highlighted_edges}
        drawn = set()
        for vertex, neighbours in graph.items():
            for neighbour, weight in neighbours:
                edge = frozenset((vertex, neighbour))
                if edge in drawn:
                    continue
                drawn.add(edge)
                x1, y1 = positions[vertex]
                x2, y2 = positions[neighbour]
                selected = edge in selected_edges
                color = "#e05252" if selected else "#b8c4d2"
                canvas.create_line(x1, y1, x2, y2, fill=color, width=4 if selected else 1.5)
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                canvas.create_rectangle(mx-11, my-9, mx+11, my+9, fill="#f7f9fc", outline="")
                canvas.create_text(mx, my, text=str(weight),
                                   fill="#b42332" if selected else "#526276",
                                   font=("Segoe UI", 8, "bold"))
        for vertex, (x, y) in positions.items():
            canvas.create_oval(x-17, y-17, x+17, y+17, fill="#1f6feb", outline="white", width=2)
            canvas.create_text(x, y, text=vertex, fill="white", font=("Segoe UI", 10, "bold"))
        canvas.create_text(12, 12, anchor="nw", text="Red edges = selected result",
                           fill="#b42332", font=("Segoe UI", 8, "bold"))

    def run_graph(self):
        if self.graph_choice.get().startswith("Graph 1"):
            graph, destination, title = graph1, "L", "GRAPH 1"
        else:
            graph, destination, title = graph2, "J", "GRAPH 2"
        if self.graph_algorithm.get().startswith("Dijkstra"):
            distances, previous = dijkstra(graph, "A")
            path = get_path(previous, destination)
            edges = list(zip(path, path[1:]))
            self.graph_rule.config(
                text="DIJKSTRA: Finds the lowest-cost route from A to the destination. "
                     "Add the weights along the red route to get its total cost.")
            lines = [f"{title} — DIJKSTRA SHORTEST PATH",
                     f"Route from A to {destination}: {' → '.join(path)}",
                     f"Total route cost: {distances[destination]}",
                     "", "Shortest distance from A to each vertex:"]
            for vertex in graph:
                lines.append(f"A to {vertex}: {distances[vertex]}")
        else:
            mst_edges, total_cost = prim(graph, "A")
            edges = [(a, b) for a, b, _w in mst_edges]
            self.graph_rule.config(
                text="PRIM: Connects all vertices using the smallest possible total edge weight, "
                     "without creating a cycle. The red lines are the Minimum Spanning Tree.")
            lines = [f"{title} — PRIM MINIMUM SPANNING TREE", "Selected connections:"]
            for a, b, weight in mst_edges:
                lines.append(f"{a} — {b}   weight {weight}")
            lines.extend(["", f"Total MST weight: {total_cost}"])
        self.set_output(self.graph_output, "\n".join(lines))
        self.draw_graph(graph, edges)

if __name__ == "__main__":
    app = DSAProjectApp()
    app.mainloop()
