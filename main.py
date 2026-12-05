
import tkinter as tk
from frontend import STSMSApp


def main():
    root = tk.Tk()
    app = STSMSApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
