
import threading
import time
import random
import shelve
from tkinter import *
from PIL import Image, ImageTk

G = 0.5
GAP = 100
score = 0
d = shelve.open("highscore/highscore") # open the file where the score is stored
highscore = d["highscore"] # get the highscore from the file

root = Tk() # creating a root that acts as an instance
root.title("Flappy bird") # setting up the title of window
WINDOW_WIDTH = 300
WINDOW_HEIGHT = 650

root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}") # giving the window its height and width
root.configure(bg="light blue") # setting the background color of the window
root.iconphoto(False, PhotoImage(file="img/flap.png")) # setting the icon of the window

class bird(): # creating a class bird

    def __init__(self):
        self.x = 15
        self.y = 15
        self.v = 0
        self.a = G
        self.bird = Canvas(root, width=25, height=25, bg="yellow", highlightthickness=0)

        # Load and resize the image
        image = Image.open("img/flap.png")  # opening the image
        img = image.resize((25, 25))  # resizing the image
        self.photo = ImageTk.PhotoImage(img)  # creating a photoimage object

        # Display the image in a Label widget
        self.disp_img = Label(root, image=self.photo, bg="light blue")
        self.disp_img.image = self.photo  # keeping the reference of the image
        self.disp_img.place(x=self.x, y=self.y)  # Initial placement of the image

        # Load and resize the image
        image_up = Image.open("img/flap_up.png")  # opening the image
        img_up = image_up.resize((25, 25))  # resizing the image
        self.photo_up = ImageTk.PhotoImage(img_up)  # creating a photoimage object

        # Display the image in a Label widget
        self.disp_img_up = Label(root, image=self.photo_up, bg="light blue")
        self.disp_img_up.image_up = self.photo_up # keeping the reference of the image
        self.disp_img_up.place(x=self.x, y=self.y)  # Initial placement of the image

        # Load and resize the image
        image = Image.open("img/flap_down.png")  # opening the image
        img = image.resize((25, 25))  # resizing the image
        self.photo_down = ImageTk.PhotoImage(img)  # creating a photoimage object

        # Display the image in a Label widget
        self.disp_img_down = Label(root, image=self.photo_down, bg="light blue")
        self.disp_img_down.image_down = self.photo_down  # keeping the reference of the image
        self.disp_img.place(x=self.x, y=self.y)  # Initial placement of the image
        

    def draw(self, x, y):
        if self.v < 0:
            self.disp_img.place_forget()
            self.disp_img_down.place_forget()
            self.disp_img_up.place(x=x, y=y-self.a*self.v)
        elif self.v > 0:
            self.disp_img.place_forget()
            self.disp_img_up.place_forget()
            self.disp_img_down.place(x=x, y=y)
        else:
            self.disp_img_down.place_forget()
            self.disp_img_up.place_forget()
            self.disp_img.place(x=x, y=y)

    def update(self): # updating position and velocity of the bird
        self.v += self.a
        self.y += self.v
        self.draw(self.x, self.y)

    def jump(self):
        self.v = -10

    def getX(self):
        return self.x
    
    def getY(self):
        return self.y


class pipe():   # creating the pipe obstacle

    def __init__(self):
        self.x = 250
        self.y = 0
        self.dx = -5
        self.dy = 0
        self.width = 50
        self.pipe1 = Canvas(root, width=self.width, height=0, bg="green", highlightthickness=1)
        self.pipe2 = Canvas(root, width=self.width, height=0, bg="green", highlightthickness=1)
        self.setHeight()

    def draw(self):  
        self.pipe1.place(x=self.x, y=self.y) 
        self.pipe2.place(x=self.x, y=self.height1+GAP)

    def update(self): # updating the position of the pipe
        self.x += self.dx
        self.draw()

    def getX(self):
        return self.x

    def setX(self, x):
        self.x = x

    def setHeight(self):
        self.height1 = random.randint(50, WINDOW_HEIGHT-GAP-100)
        self.height2 = WINDOW_HEIGHT - self.height1 - GAP
        time.sleep(0.1)
        self.pipe1.config(height=self.height1)
        self.pipe2.config(height=self.height2)

    def reset(self, x):
        self.x = x
        self.setHeight()
        self.draw()

def increaseScore():
    global score
    score += 1

sc = Canvas(root, width=50, height=25, bg="light blue", highlightthickness=0)
sc.pack(anchor=CENTER)
def displayScore():
    sc.delete("all")
    sc.create_text(25, 20, text=str(score), font=("Arial", 10))

def endGame():
    global score, highscore
    if score > highscore:
        d["highscore"] = score
        highscore = score
        d.sync()
        d.close()
    
    s = Canvas(root, width=200, height=100, bg="light green", highlightthickness=0)
    s.pack(anchor=CENTER, side=LEFT, expand=True)
    s.create_text(100, 50, text=f"Score: {score}\nHighscore: {highscore}\nPress R to restart", font=("Arial", 10))
    root.bind("r", lambda event: restart_game(s))

def restart_game(end_screen):
    end_screen.destroy()  # Remove the end game screen
    reset_game()  # Reset the game state
    root.unbind("r")  # Unbind the restart key
    root.bind("<space>", lambda _: b.jump())  # Rebind the jump key

def reset_game():
    global score, b, p, p1
    score = 0
    displayScore()
    
    # Reset bird
    b.x = 15
    b.y = 15
    b.v = 0
    b.draw(b.x, b.y)

    # Reset pipes
    p.reset(250)

    p1.reset(500)

    # Restart the game loop
    root.after(33, update)

def update():
    p.update()
    p1.update()
    b.update()
    #death check
    if ((b.getX()+25 > p.getX() and b.getX() < p.getX()+50) and (b.getY() < p.height1 or b.getY()+25 > p.height1 + GAP)) \
     or (b.getY() > WINDOW_HEIGHT or b.getY() < 0) \
     or ((b.getX()+25 > p1.getX() and b.getX() < p1.getX()+50) and (b.getY() < p1.height1 or b.getY()+25 > p1.height1 + GAP)) \
     or (b.getY() > WINDOW_HEIGHT or b.getY() < 0):
        endGame()
    else:
        # move the pipe back to the right side of the window
        if p.getX() <= 0:
            threading.Thread(target=p.setHeight).start()
            increaseScore()
            p.setX(500)
            displayScore()
        elif p1.getX() <= 0:
            threading.Thread(target=p1.setHeight).start()
            increaseScore()
            p1.setX(500)
            displayScore()
        root.after(33, update) # run itself again after 33 ms (30FPS)

b = bird()
p = pipe()
p1 = pipe()
p1.setX(500)

root.bind("<space>", lambda _: b.jump())

root.after(33, update)  # Start the game loop
root.mainloop()