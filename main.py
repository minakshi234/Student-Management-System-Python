import tkinter as tk

from login import LoginWindow
from dashboard import Dashboard


def open_dashboard():

    dashboard_root = tk.Tk()

    Dashboard(dashboard_root)

    dashboard_root.mainloop()


def main():

    login_root = tk.Tk()

    LoginWindow(
        login_root,
        open_dashboard
    )

    login_root.mainloop()


if __name__ == "__main__":
    main()