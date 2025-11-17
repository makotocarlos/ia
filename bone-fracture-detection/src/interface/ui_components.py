from tkinter import Tk, Frame, Label, Button, Canvas, filedialog
from PIL import Image, ImageTk

class UIComponents:
    def __init__(self, master):
        self.master = master
        self.master.title("Bone Fracture Detection")
        self.master.geometry("800x600")

        self.frame = Frame(self.master)
        self.frame.pack(pady=20)

        self.label = Label(self.frame, text="Upload a Radiograph Image", font=("Helvetica", 16))
        self.label.pack()

        self.upload_button = Button(self.frame, text="Upload Image", command=self.upload_image)
        self.upload_button.pack(pady=10)

        self.canvas = Canvas(self.frame, width=400, height=400)
        self.canvas.pack()

        self.detect_button = Button(self.frame, text="Detect Fracture", command=self.detect_fracture)
        self.detect_button.pack(pady=10)

        self.result_label = Label(self.frame, text="", font=("Helvetica", 14))
        self.result_label.pack(pady=10)

        self.image_path = None

    def upload_image(self):
        self.image_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg;*.jpeg;*.png")])
        if self.image_path:
            self.display_image()

    def display_image(self):
        img = Image.open(self.image_path)
        img = img.resize((400, 400), Image.ANTIALIAS)
        self.img_tk = ImageTk.PhotoImage(img)
        self.canvas.create_image(0, 0, anchor="nw", image=self.img_tk)

    def detect_fracture(self):
        if self.image_path:
            # Here you would call the fracture detection logic
            # For now, we will simulate a detection result
            self.result_label.config(text="Fracture Detected!")  # Placeholder result
        else:
            self.result_label.config(text="Please upload an image first.")