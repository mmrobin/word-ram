import tkinter as tk

class window(tk.Tk):

    def __init__(self, machine):
        # we want to be connected to a machine before we start the display
        self.machine = machine
        super().__init__()

        self.title("Word RAM virtual machine")
        self.resizable(False, False)
        self.geometry = "1600x800"

        self.frame = tk.Frame(self, width=1600, height=800)
        self.frame.pack()

        # convenient data structure to keep track of register displays
        # these setup routines will probably become separate methods
        # from __init__ soon
        self.register_label_vars = {}
        self.register_labels = {}
        self.register_frame = tk.Frame(self, width=160, height=800)
        for i in range(0, 16):
            new_label_var = tk.StringVar()
            new_label_var.set(f"{self.machine.core.registers[i]}")
            self.register_label_vars[i] = new_label_var
            self.register_labels[i] = tk.Label(self, textvariable=self.register_label_vars[i])
            # self.


        # start the tk loop when the interface is created
        self.mainloop()


test_window = window()