# Run command python main.py
import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime

from database import initialize_database
from task_manager import TaskManager

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class TodoApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("TaskFlow - To Do List")
        self.geometry("1200x750")
        self.minsize(1000, 650)

        self.manager = TaskManager()

        self.current_filter = "All"
        self.editing_task_id = None

        self.setup_colors()
        self.setup_layout()
        self.refresh_tasks()

    def setup_colors(self):

        self.bg_color = "#0B1120"
        self.sidebar_color = "#111827"
        self.card_color = "#172033"
        self.input_color = "#1E293B"

        self.primary_color = "#3B82F6"
        self.primary_hover = "#2563EB"

        self.text_color = "#F8FAFC"
        self.secondary_text = "#94A3B8"

        self.green = "#22C55E"
        self.red = "#EF4444"
        self.orange = "#F59E0B"

        self.configure(fg_color=self.bg_color)

    # -----------------------------------------------------
    # MAIN LAYOUT
    # -----------------------------------------------------

    def setup_layout(self):

        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()
        self.create_main_area()

    # -----------------------------------------------------
    # SIDEBAR
    # -----------------------------------------------------

    def create_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=240,
            corner_radius=0,
            fg_color=self.sidebar_color
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.sidebar.grid_propagate(False)

        # Logo
        logo_frame = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )
        logo_frame.pack(
            fill="x",
            padx=25,
            pady=(30, 20)
        )

        logo = ctk.CTkLabel(
            logo_frame,
            text="✓",
            font=ctk.CTkFont(size=30, weight="bold"),
            text_color=self.primary_color
        )
        logo.pack(side="left")

        title = ctk.CTkLabel(
            logo_frame,
            text=" TaskFlow",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color=self.text_color
        )
        title.pack(side="left")

        # Navigation title
        nav_title = ctk.CTkLabel(
            self.sidebar,
            text="TASKS",
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color=self.secondary_text
        )

        nav_title.pack(
            anchor="w",
            padx=28,
            pady=(20, 10)
        )

        # Navigation buttons
        self.all_button = self.create_nav_button(
            "📋  All Tasks",
            "All"
        )

        self.pending_button = self.create_nav_button(
            "⏳  Pending",
            "Pending"
        )

        self.completed_button = self.create_nav_button(
            "✓  Completed",
            "Completed"
        )

        self.high_button = self.create_nav_button(
            "🔥  High Priority",
            "High"
        )

        # Spacer
        spacer = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )
        spacer.pack(fill="both", expand=True)

        # Clear completed
        clear_button = ctk.CTkButton(
            self.sidebar,
            text="Clear Completed",
            height=40,
            corner_radius=10,
            fg_color="#1F2937",
            hover_color="#374151",
            command=self.clear_completed
        )

        clear_button.pack(
            fill="x",
            padx=20,
            pady=(10, 10)
        )

        # Developer branding
        developer = ctk.CTkLabel(
            self.sidebar,
            text="Developed by Janavi",
            font=ctk.CTkFont(size=12),
            text_color=self.secondary_text
        )

        developer.pack(
            pady=(5, 25)
        )

    def create_nav_button(self, text, filter_name):

        button = ctk.CTkButton(
            self.sidebar,
            text=text,
            height=44,
            corner_radius=10,
            anchor="w",
            fg_color="transparent",
            hover_color="#1E293B",
            text_color=self.secondary_text,
            font=ctk.CTkFont(size=14),
            command=lambda: self.change_filter(filter_name)
        )

        button.pack(
            fill="x",
            padx=15,
            pady=3
        )

        return button

    # -----------------------------------------------------
    # MAIN AREA
    # -----------------------------------------------------

    def create_main_area(self):

        self.main = ctk.CTkFrame(
            self,
            fg_color=self.bg_color,
            corner_radius=0
        )

        self.main.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=0,
            pady=0
        )

        self.main.grid_columnconfigure(0, weight=1)
        self.main.grid_rowconfigure(3, weight=1)

        self.create_header()
        self.create_statistics()
        self.create_toolbar()
        self.create_task_area()

    # -----------------------------------------------------
    # HEADER
    # -----------------------------------------------------

    def create_header(self):

        header = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        header.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=35,
            pady=(30, 10)
        )

        header.grid_columnconfigure(0, weight=1)

        heading = ctk.CTkLabel(
            header,
            text="Good Evening! 👋",
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color=self.text_color
        )

        heading.grid(
            row=0,
            column=0,
            sticky="w"
        )

        subtitle = ctk.CTkLabel(
            header,
            text="Manage your tasks and stay productive.",
            font=ctk.CTkFont(size=14),
            text_color=self.secondary_text
        )

        subtitle.grid(
            row=1,
            column=0,
            sticky="w",
            pady=(5, 0)
        )

        self.mode_switch = ctk.CTkSwitch(
            header,
            text="",
            command=self.change_appearance,
            width=50
        )

        self.mode_switch.grid(
            row=0,
            column=1,
            rowspan=2,
            padx=10
        )

    # -----------------------------------------------------
    # STATISTICS
    # -----------------------------------------------------

    def create_statistics(self):

        self.stats_frame = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        self.stats_frame.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=35,
            pady=15
        )

        for i in range(4):
            self.stats_frame.grid_columnconfigure(
                i,
                weight=1
            )

        self.total_card = self.create_stat_card(
            self.stats_frame,
            0,
            "Total Tasks",
            "0",
            self.primary_color
        )

        self.pending_card = self.create_stat_card(
            self.stats_frame,
            1,
            "Pending",
            "0",
            self.orange
        )

        self.completed_card = self.create_stat_card(
            self.stats_frame,
            2,
            "Completed",
            "0",
            self.green
        )

        self.high_card = self.create_stat_card(
            self.stats_frame,
            3,
            "High Priority",
            "0",
            self.red
        )

    def create_stat_card(
        self,
        parent,
        column,
        title,
        value,
        color
    ):

        card = ctk.CTkFrame(
            parent,
            height=95,
            corner_radius=15,
            fg_color=self.card_color
        )

        card.grid(
            row=0,
            column=column,
            sticky="ew",
            padx=6
        )

        card.grid_propagate(False)

        value_label = ctk.CTkLabel(
            card,
            text=value,
            font=ctk.CTkFont(size=26, weight="bold"),
            text_color=color
        )

        value_label.pack(
            anchor="w",
            padx=18,
            pady=(15, 0)
        )

        title_label = ctk.CTkLabel(
            card,
            text=title,
            font=ctk.CTkFont(size=12),
            text_color=self.secondary_text
        )

        title_label.pack(
            anchor="w",
            padx=18,
            pady=(0, 10)
        )

        return value_label

    # -----------------------------------------------------
    # TOOLBAR
    # -----------------------------------------------------

    def create_toolbar(self):

        toolbar = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        toolbar.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=35,
            pady=(5, 10)
        )

        toolbar.grid_columnconfigure(0, weight=1)

        self.search_entry = ctk.CTkEntry(
            toolbar,
            placeholder_text="🔍  Search tasks...",
            height=42,
            corner_radius=10,
            fg_color=self.input_color,
            border_width=0
        )

        self.search_entry.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=(0, 10)
        )

        self.search_entry.bind(
            "<KeyRelease>",
            lambda event: self.refresh_tasks()
        )

        add_button = ctk.CTkButton(
            toolbar,
            text="+  Add Task",
            width=130,
            height=42,
            corner_radius=10,
            fg_color=self.primary_color,
            hover_color=self.primary_hover,
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.open_add_dialog
        )

        add_button.grid(
            row=0,
            column=1
        )

    # -----------------------------------------------------
    # TASK AREA
    # -----------------------------------------------------

    def create_task_area(self):

        self.task_scroll = ctk.CTkScrollableFrame(
            self.main,
            fg_color="transparent",
            corner_radius=0
        )

        self.task_scroll.grid(
            row=3,
            column=0,
            sticky="nsew",
            padx=28,
            pady=(0, 20)
        )

    # -----------------------------------------------------
    # TASK CARD
    # -----------------------------------------------------

    def create_task_card(self, task):

        (
            task_id,
            title,
            description,
            priority,
            due_date,
            completed,
            created_at
        ) = task

        card = ctk.CTkFrame(
            self.task_scroll,
            corner_radius=14,
            fg_color=self.card_color
        )

        card.pack(
            fill="x",
            padx=7,
            pady=6
        )

        card.grid_columnconfigure(1, weight=1)

        # Checkbox
        checkbox = ctk.CTkCheckBox(
            card,
            text="",
            width=25,
            command=lambda tid=task_id:
            self.toggle_task(tid)
        )

        checkbox.grid(
            row=0,
            column=0,
            rowspan=3,
            padx=(15, 5),
            pady=15
        )

        if completed:
            checkbox.select()

        # Task title
        title_color = (
            self.secondary_text
            if completed
            else self.text_color
        )

        title_text = (
            f"✓  {title}"
            if completed
            else title
        )

        title_label = ctk.CTkLabel(
            card,
            text=title_text,
            font=ctk.CTkFont(
                size=16,
                weight="bold"
            ),
            text_color=title_color,
            anchor="w"
        )

        title_label.grid(
            row=0,
            column=1,
            sticky="w",
            pady=(13, 2)
        )

        # Description
        description_text = description if description else "No description"

        description_label = ctk.CTkLabel(
            card,
            text=description_text,
            font=ctk.CTkFont(size=12),
            text_color=self.secondary_text,
            anchor="w"
        )

        description_label.grid(
            row=1,
            column=1,
            sticky="w",
            pady=2
        )

        # Due date
        due_text = (
            f"📅 {due_date}"
            if due_date
            else "📅 No due date"
        )

        due_label = ctk.CTkLabel(
            card,
            text=due_text,
            font=ctk.CTkFont(size=11),
            text_color=self.secondary_text
        )

        due_label.grid(
            row=2,
            column=1,
            sticky="w",
            pady=(2, 13)
        )

        # Priority
        priority_colors = {
            "High": self.red,
            "Medium": self.orange,
            "Low": self.green
        }

        priority_label = ctk.CTkLabel(
            card,
            text=priority.upper(),
            width=80,
            height=28,
            corner_radius=8,
            fg_color=priority_colors.get(
                priority,
                self.primary_color
            ),
            text_color="white",
            font=ctk.CTkFont(
                size=10,
                weight="bold"
            )
        )

        priority_label.grid(
            row=0,
            column=2,
            padx=10,
            pady=(15, 5)
        )

        # Edit button
        edit_button = ctk.CTkButton(
            card,
            text="✎",
            width=35,
            height=30,
            corner_radius=7,
            fg_color="#263449",
            hover_color="#334155",
            command=lambda tid=task_id:
            self.open_edit_dialog(tid)
        )

        edit_button.grid(
            row=1,
            column=2,
            padx=10,
            pady=2
        )

        # Delete button
        delete_button = ctk.CTkButton(
            card,
            text="🗑",
            width=35,
            height=30,
            corner_radius=7,
            fg_color="#3A1F25",
            hover_color="#5A252E",
            text_color="#FCA5A5",
            command=lambda tid=task_id:
            self.delete_task(tid)
        )

        delete_button.grid(
            row=2,
            column=2,
            padx=10,
            pady=(2, 13)
        )

    # -----------------------------------------------------
    # REFRESH TASKS
    # -----------------------------------------------------

    def refresh_tasks(self):

        for widget in self.task_scroll.winfo_children():
            widget.destroy()

        tasks = self.manager.get_all_tasks()

        search_text = self.search_entry.get().strip().lower()

        filtered_tasks = []

        for task in tasks:

            (
                task_id,
                title,
                description,
                priority,
                due_date,
                completed,
                created_at
            ) = task

            # Search
            if search_text:

                searchable = (
                    f"{title} "
                    f"{description} "
                    f"{priority}"
                ).lower()

                if search_text not in searchable:
                    continue

            # Filters
            if self.current_filter == "Pending":
                if completed:
                    continue

            elif self.current_filter == "Completed":
                if not completed:
                    continue

            elif self.current_filter == "High":
                if priority != "High":
                    continue

            filtered_tasks.append(task)

        if not filtered_tasks:

            empty = ctk.CTkLabel(
                self.task_scroll,
                text="No tasks found.\nAdd a new task to get started!",
                font=ctk.CTkFont(size=16),
                text_color=self.secondary_text
            )

            empty.pack(
                pady=80
            )

        else:

            for task in filtered_tasks:
                self.create_task_card(task)

        self.update_statistics()

    # -----------------------------------------------------
    # STATISTICS UPDATE
    # -----------------------------------------------------

    def update_statistics(self):

        total, pending, completed, high = \
            self.manager.statistics()

        self.total_card.configure(
            text=str(total)
        )

        self.pending_card.configure(
            text=str(pending)
        )

        self.completed_card.configure(
            text=str(completed)
        )

        self.high_card.configure(
            text=str(high)
        )

    # -----------------------------------------------------
    # FILTER
    # -----------------------------------------------------

    def change_filter(self, filter_name):

        self.current_filter = filter_name

        buttons = {
            "All": self.all_button,
            "Pending": self.pending_button,
            "Completed": self.completed_button,
            "High": self.high_button
        }

        for name, button in buttons.items():

            if name == filter_name:

                button.configure(
                    fg_color=self.primary_color,
                    text_color="white"
                )

            else:

                button.configure(
                    fg_color="transparent",
                    text_color=self.secondary_text
                )

        self.refresh_tasks()

    # -----------------------------------------------------
    # ADD TASK DIALOG
    # -----------------------------------------------------

    def open_add_dialog(self):

        self.editing_task_id = None

        dialog = TaskDialog(
            self,
            title="Add New Task",
            on_save=self.save_new_task
        )

        dialog.grab_set()

    # -----------------------------------------------------
    # SAVE NEW TASK
    # -----------------------------------------------------

    def save_new_task(
        self,
        title,
        description,
        priority,
        due_date,
        dialog
    ):

        if not title.strip():

            messagebox.showwarning(
                "Missing Information",
                "Please enter a task title.",
                parent=dialog
            )

            return

        if due_date:

            try:
                datetime.strptime(
                    due_date,
                    "%Y-%m-%d"
                )

            except ValueError:

                messagebox.showwarning(
                    "Invalid Date",
                    "Use date format: YYYY-MM-DD",
                    parent=dialog
                )

                return

        self.manager.create_task(
            title,
            description,
            priority,
            due_date
        )

        dialog.destroy()

        self.refresh_tasks()

    # -----------------------------------------------------
    # EDIT TASK
    # -----------------------------------------------------

    def open_edit_dialog(self, task_id):

        task = self.manager.get_single_task(task_id)

        if not task:
            return

        dialog = TaskDialog(
            self,
            title="Edit Task",
            task=task,
            on_save=lambda title,
                       description,
                       priority,
                       due_date,
                       dlg:
            self.save_edited_task(
                task_id,
                title,
                description,
                priority,
                due_date,
                dlg
            )
        )

        dialog.grab_set()

    def save_edited_task(
        self,
        task_id,
        title,
        description,
        priority,
        due_date,
        dialog
    ):

        if not title.strip():

            messagebox.showwarning(
                "Missing Information",
                "Please enter a task title.",
                parent=dialog
            )

            return

        if due_date:

            try:
                datetime.strptime(
                    due_date,
                    "%Y-%m-%d"
                )

            except ValueError:

                messagebox.showwarning(
                    "Invalid Date",
                    "Use date format: YYYY-MM-DD",
                    parent=dialog
                )

                return

        self.manager.edit_task(
            task_id,
            title,
            description,
            priority,
            due_date
        )

        dialog.destroy()

        self.refresh_tasks()

    # -----------------------------------------------------
    # TOGGLE
    # -----------------------------------------------------

    def toggle_task(self, task_id):

        self.manager.change_status(task_id)

        self.refresh_tasks()

    # -----------------------------------------------------
    # DELETE
    # -----------------------------------------------------

    def delete_task(self, task_id):

        confirm = messagebox.askyesno(
            "Delete Task",
            "Are you sure you want to delete this task?"
        )

        if confirm:

            self.manager.remove_task(task_id)

            self.refresh_tasks()

    # -----------------------------------------------------
    # CLEAR COMPLETED
    # -----------------------------------------------------

    def clear_completed(self):

        confirm = messagebox.askyesno(
            "Clear Completed",
            "Delete all completed tasks?"
        )

        if confirm:

            self.manager.remove_completed()

            self.refresh_tasks()

    # -----------------------------------------------------
    # APPEARANCE
    # -----------------------------------------------------

    def change_appearance(self):

        current = ctk.get_appearance_mode()

        if current == "Dark":
            ctk.set_appearance_mode("light")
        else:
            ctk.set_appearance_mode("dark")


# =========================================================
# TASK DIALOG
# =========================================================

class TaskDialog(ctk.CTkToplevel):

    def __init__(
        self,
        parent,
        title,
        on_save,
        task=None
    ):

        super().__init__(parent)

        self.on_save = on_save
        self.task = task

        self.title(title)
        self.geometry("500x560")
        self.resizable(False, False)

        self.configure(
            fg_color=parent.bg_color
        )

        self.create_ui()

    def create_ui(self):

        # Header
        header = ctk.CTkLabel(
            self,
            text=(
                "Edit Task"
                if self.task
                else "Create New Task"
            ),
            font=ctk.CTkFont(
                size=24,
                weight="bold"
            )
        )

        header.pack(
            anchor="w",
            padx=30,
            pady=(25, 5)
        )

        subtitle = ctk.CTkLabel(
            self,
            text="Fill in the details below.",
            font=ctk.CTkFont(size=12),
            text_color="#94A3B8"
        )

        subtitle.pack(
            anchor="w",
            padx=30,
            pady=(0, 20)
        )

        # Title
        ctk.CTkLabel(
            self,
            text="Task Title *",
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            )
        ).pack(
            anchor="w",
            padx=30,
            pady=(5, 5)
        )

        self.title_entry = ctk.CTkEntry(
            self,
            height=42,
            placeholder_text="Enter task title..."
        )

        self.title_entry.pack(
            fill="x",
            padx=30
        )

        # Description
        ctk.CTkLabel(
            self,
            text="Description",
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            )
        ).pack(
            anchor="w",
            padx=30,
            pady=(15, 5)
        )

        self.description_entry = ctk.CTkTextbox(
            self,
            height=90
        )

        self.description_entry.pack(
            fill="x",
            padx=30
        )

        # Priority
        ctk.CTkLabel(
            self,
            text="Priority",
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            )
        ).pack(
            anchor="w",
            padx=30,
            pady=(15, 5)
        )

        self.priority_menu = ctk.CTkOptionMenu(
            self,
            values=[
                "Low",
                "Medium",
                "High"
            ],
            height=40
        )

        self.priority_menu.pack(
            fill="x",
            padx=30
        )

        # Due Date
        ctk.CTkLabel(
            self,
            text="Due Date",
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            )
        ).pack(
            anchor="w",
            padx=30,
            pady=(15, 5)
        )

        self.date_entry = ctk.CTkEntry(
            self,
            height=40,
            placeholder_text="YYYY-MM-DD"
        )

        self.date_entry.pack(
            fill="x",
            padx=30
        )

        # Buttons
        button_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        button_frame.pack(
            fill="x",
            padx=30,
            pady=25
        )

        cancel_button = ctk.CTkButton(
            button_frame,
            text="Cancel",
            height=42,
            fg_color="#374151",
            hover_color="#4B5563",
            command=self.destroy
        )

        cancel_button.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 5)
        )

        save_button = ctk.CTkButton(
            button_frame,
            text=(
                "Update Task"
                if self.task
                else "Create Task"
            ),
            height=42,
            fg_color="#3B82F6",
            hover_color="#2563EB",
            command=self.save
        )

        save_button.pack(
            side="right",
            fill="x",
            expand=True,
            padx=(5, 0)
        )

        # Developer branding
        ctk.CTkLabel(
            self,
            text="Developed by Janavi",
            font=ctk.CTkFont(size=11),
            text_color="#64748B"
        ).pack(
            pady=(0, 15)
        )

        # Load existing task
        if self.task:

            (
                task_id,
                title,
                description,
                priority,
                due_date,
                completed,
                created_at
            ) = self.task

            self.title_entry.insert(
                0,
                title
            )

            if description:
                self.description_entry.insert(
                    "1.0",
                    description
                )

            self.priority_menu.set(
                priority
            )

            if due_date:
                self.date_entry.insert(
                    0,
                    due_date
                )

    def save(self):

        title = self.title_entry.get()

        description = self.description_entry.get(
            "1.0",
            "end"
        ).strip()

        priority = self.priority_menu.get()

        due_date = self.date_entry.get().strip()

        self.on_save(
            title,
            description,
            priority,
            due_date,
            self
        )


# =========================================================
# APPLICATION START
# =========================================================

if __name__ == "__main__":

    initialize_database()

    app = TodoApp()

    app.change_filter("All")

    app.mainloop()