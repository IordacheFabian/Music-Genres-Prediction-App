import customtkinter as ctk
from settings import *
from ctypes import windll, c_int, byref, sizeof

from model import predict_genre

class App(ctk.CTk):
    def __init__(self):
        super().__init__(fg_color=FG_COLOR)
        self.title('')
        self.iconbitmap('music.ico')
        self.geometry('300x400')
        self.resizable(False, False)
        self.change_title_bar_color()

        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1, uniform='a')
        self.rowconfigure(1, weight=2, uniform='a')

        # widgets
        Title(self)
        Inputs(self)

        self.mainloop()

    def change_title_bar_color(self):
        try:
            HWND = windll.user32.GetParent(self.winfo_id())
            DWMWA_ATTRIBUTE = 35
            COLOR = TITLE_HEX_COLOR
            windll.dwmapi.DwmSetWindowAttribute(HWND, DWMWA_ATTRIBUTE, byref(c_int(COLOR)), sizeof(c_int))
        except:
            pass

class Title(ctk.CTkLabel):
    def __init__(self, parent):
        font = ctk.CTkFont(family=FONT, size=MAIN_TEXT_SIZE, weight='bold')
        super().__init__(master=parent, text='⚡ Music Genres', font=font, text_color=WHITE)
        self.grid(column=0, row=0, sticky='nsew')

class Inputs(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(master=parent, fg_color=WHITE, corner_radius=15)
        self.grid(column=0, row=1, sticky='nsew', padx=5, pady=5)

        self.columnconfigure(0, weight=1, uniform='b')
        self.rowconfigure((0, 1, 2, 3), weight=1, uniform='b')

        font = ctk.CTkFont(family=FONT, size=22, weight='bold')
        self.song_name_input = ctk.CTkEntry(
            self,
            placeholder_text='Song name...',
            width=200,
            height=100,
            corner_radius=15,
            fg_color=GRAY,
            border_width=0,
            font=font,
            text_color=LIGHT_BLACK
        )

        self.song_name_input.grid(row=0, column=0, padx=10, pady=10, sticky='nsew')

        self.artist_name_input = ctk.CTkEntry(
            self,
            placeholder_text='Artist name...',
            width=200,
            height=100,
            corner_radius=15,
            fg_color=GRAY,
            border_width=0,
            font=font,
            text_color=LIGHT_BLACK
        )

        self.artist_name_input.grid(row=1, column=0, padx=10, pady=10, sticky='nsew')

        show_button = ctk.CTkButton(
            self,
            text='Get',
            width=40,
            height=40,
            corner_radius=50,
            fg_color=FG_COLOR,
            command=self.run_model,
            font=font
        )
        show_button.grid(row=2, column=0, sticky='e', padx=10)

        label_font = ctk.CTkFont(family=FONT, size=22, weight='bold')

        self.result_label = ctk.CTkLabel(
            self,
            text='Genre',
            text_color=LIGHT_BLACK,
            font=font
        )
        self.result_label.grid(row=3, column=0, sticky='nsew', padx = 10)

    def run_model(self):
        song_name = self.song_name_input.get()
        artist_name = self.artist_name_input.get()

        self.result_label.configure(text=f'🎵 Music genre is {predict_genre(song_name, artist_name)} 🎵')