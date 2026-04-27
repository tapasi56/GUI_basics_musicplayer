from tkinter import *

root = Tk()
root.geometry("100x100")
root.title("Music player")

frame= Frame(root)
frame.pack()

player = Label(root, text="Now playing:" ).place(x=40,y=60)
player_2= Listbox(root, height= 200, width= 200, font= "arial")

player_2.insert(1, "Song A- The Intro")
player_2.insert(2, "Song B- Cool Beats")
player_2.insert(3, "Song C- Python Rap")
player_2.insert(4, "Song D- Coding LoFi")
player_2.insert(5, "Song E- Outro")

bottom_frame = Frame(root, height= 20, width= 20, font= "arial")
bottom_frame.pack(side=BOTTOM)
btn = Button(root, text="Play",bd = '5', bg= "green" ).pack(pady=10)
btn_2 = Button(root, text="Pause", bd='5',bg="orange" ).pack(pady=10)
btn_3 = Button(root, text="Next", bd='5',bg="light blue" ).pack(pady=10)

root.mainloop()
