from tkinter import *
import tkinter as tk

import requests



def Mister_Glok(prompt):





    url = "https://chud.burntheatlantic.com/?prompt={prompt}"

    try:
        r = requests.get(url)


        if r.status_code == 200:
            result = r.json()
            returned = result["response"]
            return returned

        else:
            return f"Server error: {r.status_code}"

    except Exception as e:
        return f"Connection failed: {e}"



def show_chat():

    user_input = entry2.get()

    response = Mister_Glok(user_input)

    chat_display.insert(END, f"You: {user_input}\n")
    chat_display.insert(END, f"Glok:{response}\n")

    chat_screen.tkraise()

def Initialise_UI():

    global root, chat_screen, chat_display, entry2


    root = tk.Tk()
    root.geometry("1600x900")
    root.title("Yahoo AI")

    main_screen = tk.Frame(root, bg="white")
    chat_screen = tk.Frame(root, bg="#6A0DAD")  # retro purple

    for frame in (main_screen, chat_screen):
        frame.place(relwidth=1, relheight=1)



    chat_container = tk.Frame(chat_screen, bg="white", bd=4, relief="ridge")
    chat_container.pack(padx=200, pady=120, fill="both", expand=True)

    chat_title = tk.Label(
        chat_container,
        text="Chat to Glok!",
        font=("Helvetica", 28, "bold"),
        bg="#6A0DAD",
        fg="white"
    )
    chat_title.pack(fill="x")

    chat_display = tk.Text(
        chat_container,
        font=("Courier", 16),
        bg="white",
        fg="black",
        height=20,
        bd=2,
        relief="solid",
        highlightthickness=1,
        highlightbackground="gray"
    )

    chat_display.pack(fill="both", expand=True, padx=10, pady=10)

    chat_entry = tk.Entry(chat_container, font=("Helvetica", 16),     bd=2,
        relief="solid",
        highlightthickness=1,
        highlightbackground="gray")
    chat_entry.pack(fill="x", padx=10, pady=10, ipady=8)




    YahooTitle = tk.PhotoImage(file="yahoo.png")
    YahooTitle = YahooTitle.subsample(2, 2)

    tk.Frame(main_screen, bg="white").pack(expand=True)

    center_frame = tk.Frame(main_screen, bg="white")
    center_frame.pack()

    YahooTitle_label = tk.Label(center_frame, image=YahooTitle, bg="white")
    YahooTitle_label.image = YahooTitle
    YahooTitle_label.pack(pady=10)

    fake_frame = tk.Frame(center_frame, bg="white")
    fake_frame.pack(pady=15)

    links = ["Images", "Video", "Local", "Shopping", "More"]

    for text in links:
        label = tk.Label(
            fake_frame,
            text=text,
            fg="blue",
            bg="white",
            font=("Helvetica", 16, "underline"),
            cursor="hand2"
        )
        label.pack(side="left", padx=35)


    input_frame = tk.Frame(center_frame, bg="white")
    input_frame.pack(pady=10)

    entry2 = tk.Entry(
        input_frame,
        width=40,
        font=("Helvetica", 18),
        bd=2,
        relief="solid",
        highlightthickness=1,
        highlightbackground="gray"
    )
    entry2.pack(side="left", padx=10, ipady=6)
    tk.Label(root, text="Input:").pack(side="left", padx=10, ipady=6)

    button = tk.Button(
        input_frame,
        text="Talk to Glok!",
        font=("Helvetica", 20),
        command=show_chat
    )

    button.pack(side="left", padx=10)

    return_button = tk.Button(
        chat_screen,
        text="Return to Main Screen",
        font=("Helvetica", 14),
        command=lambda: main_screen.tkraise()
    )

    return_button.pack(pady=10)



    tk.Frame(main_screen, bg="white").pack(expand=True)

    main_screen.tkraise()

    root.mainloop()

Initialise_UI()
