import tkinter as tk
from tkinter import messagebox
import time 
#import sys
#sys.setrecursionlimit(30000)
class QuizTimer:
    def __init__(self, parent, labelInstance,timerInSec,timerdisable):
        self.root = parent
        self.timer_label = labelInstance
        self.timerdisable = timerdisable
       # timer_label = Label(parent, text="1:00", font=("Helvetica", 48))
    
        
        self.time_left = 1*timerInSec
        self.running = True
        self.update_timer()
    def stop_timer(self):
        self.running = False #time stop
        self.timerdisable() #disables button
    def start_timer(self):
        if not self.running:
            self.running = True
            self.update_timer()
    def reset_timer(self):
         self.running = False
         self.start_button.config(text="Start")
         self.time_left=1*60
         self.update_timer()

    def update_timer(self):
        minutes = self.time_left // 60
        seconds = self.time_left % 60
        if self.running:
            self.timer_label.config(text=f"{minutes:02}:{seconds:02}")

        if self.running and self.time_left > 0:
            self.time_left -= 1
            self.root.after(1000, self.update_timer)
        elif self.time_left==0:
           self.timerdisable()
           messagebox.showwarning("TIME'S UP")
#if __name__ == "__main__":
   # root=tk.Tk()
    #app=QuizTimer(root)
    #root.mainloop()
