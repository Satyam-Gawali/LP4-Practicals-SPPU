import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
import exifread
import hashlib
import cv2
import numpy as np
import matplotlib.pyplot as plt

# ---------- Functions ----------

def select_image():
    global image_path
    image_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp")]
    )
    if image_path:
        lbl_image.config(text=os.path.basename(image_path))
    else:
        lbl_image.config(text="No image selected")


def extract_metadata():
    if not image_path:
        messagebox.showerror("Error", "Please select an image first!")
        return
    output = ""
    try:
        with open(image_path, 'rb') as f:
            tags = exifread.process_file(f)
            if not tags:
                output = "No EXIF metadata found in this image."
            else:
                for tag in tags.keys():
                    output += f"{tag}: {tags[tag]}\n"
    except Exception as e:
        output = f"Error reading metadata: {str(e)}"

    txt_output.delete(1.0, tk.END)
    txt_output.insert(tk.END, "--- Metadata ---\n" + output)


def calculate_hash():
    if not image_path:
        messagebox.showerror("Error", "Please select an image first!")
        return
    with open(image_path, 'rb') as f:
        data = f.read()
        md5 = hashlib.md5(data).hexdigest()
        sha1 = hashlib.sha1(data).hexdigest()
        sha256 = hashlib.sha256(data).hexdigest()
    txt_output.delete(1.0, tk.END)
    txt_output.insert(tk.END, f"--- Hashes ---\nMD5: {md5}\nSHA1: {sha1}\nSHA256: {sha256}")

def detect_tampering():
    if not image_path:
        messagebox.showerror("Error", "Please select an image first!")
        return
    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    laplacian_var = cv2.Laplacian(image, cv2.CV_64F).var()
    result = f"Laplacian Variance (blurriness): {laplacian_var:.2f}\n"
    result += "Warning: Image may be tampered or heavily compressed!" if laplacian_var < 100 else "Image seems fine."
    txt_output.delete(1.0, tk.END)
    txt_output.insert(tk.END, "--- Tampering Check ---\n" + result)

def show_histogram():
    if not image_path:
        messagebox.showerror("Error", "Please select an image first!")
        return
    image = cv2.imread(image_path)
    color = ('b','g','r')
    plt.figure()
    plt.title("Color Histogram")
    plt.xlabel("Bins")
    plt.ylabel("Number of Pixels")
    for i, col in enumerate(color):
        hist = cv2.calcHist([image], [i], None, [256], [0,256])
        plt.plot(hist, color=col)
        plt.xlim([0,256])
    plt.show()

# ---------- GUI ----------
root = tk.Tk()
root.title("Image Forensic Tool")
root.geometry("800x700")
#root.resizable(False, False)

image_path = ""

# Widgets
btn_select = tk.Button(root, text="Select Image", command=select_image, width=20)
btn_select.pack(pady=10)

lbl_image = tk.Label(root, text="No image selected", fg="blue")
lbl_image.pack(pady=5)

btn_metadata = tk.Button(root, text="Extract Metadata", command=extract_metadata, width=20)
btn_metadata.pack(pady=5)

btn_hash = tk.Button(root, text="Calculate Hashes", command=calculate_hash, width=20)
btn_hash.pack(pady=5)

btn_tamper = tk.Button(root, text="Tampering Detection", command=detect_tampering, width=20)
btn_tamper.pack(pady=5)

btn_hist = tk.Button(root, text="Show Histogram", command=show_histogram, width=20)
btn_hist.pack(pady=5)

txt_output = tk.Text(root, height=20, width=70)
txt_output.pack(pady=10)

root.mainloop()
