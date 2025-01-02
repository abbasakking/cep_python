import tkinter as tk
from tkinter import Label
from PIL import Image, ImageTk  # Make sure you have Pillow installed for image handling

# Create a simple window
def end_page():
    # Initialize main window
    window = tk.Tk()
    window.title("End_page")
    window.geometry("700x450")
    window.configure(bg="#f1faff")  # White background
    
    # Display confirmation message
    thank_you_label = Label(window, text="Thank you for choosing our bus service!", font=("Arial", 24), bg="#f1faff", fg="green")
    thank_you_label.pack(pady=40)

# Create and display the confirmation message below
    confirmation_label = Label(window, text="Your journey is our priority.", font=("Arial", 15, "bold"), bg="#f1faff", fg="black")
    confirmation_label.pack(pady=20)
    confirmation_label = Label(window, text="Wishing you safe travels and a great experience ahead!", font=("Arial", 15, "bold"), bg="#f1faff", fg="black")
    confirmation_label.pack(pady=10)

    # Load and display an image (ensure image file is in the same directory or provide a path)
    image = Image.open("cep image 6.webp")  # Replace with your image file name
    image = image.resize((200,150))  # Resize to fit well in the window
    img = ImageTk.PhotoImage(image)
    
    image_label = Label(window, image=img, bg="#f1faff")
    image_label.image = img  # Keep a reference to the image to prevent it from being garbage collected
    image_label.pack(pady=20)
    next_button = tk.Button(window, text="  end  ", font=("Arial", 15), bg="#C6F4D6", fg="black",command=lambda:window.destroy())
    next_button.place(x=600, y=390)
    # Show the window
    window.mainloop()

# Call the function to display the end page
end_page()
