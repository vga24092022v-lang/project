from customtkinter import*
import random 
import time

set_appearance_mode("dark")
set_default_color_theme("blue")

class App(CTk):
    def __init__(self):
        super().__init__()

        self.title("Weather")
        self.geometry("300x400")
        self.resizable(False, False)
        self.configure(fg_color="#0a0a1a")

        self.temp = 15
        self.condition = "Sunny"
        self.city = "Przemysl"
        self.icon = "☀"

        self.ui()


    def ui(self):
        CTkLabel(self, text = "WEATHER", font = ("Orbitron", 16, "bold"), text_color="#548977").pack(pady = 10)

        self.city_label = CTkLabel(self, text=self.city, font = ("Orbitron", 12), text_color="#ffffff")
        self.city_label.pack(pady = (0, 10))

        self.icon_label = CTkLabel(self, text=self.icon, font = ("Segoe UI Emoji", 40), text_color="#ffffff")
        self.icon_label.pack(pady = (10, 5))

        self.temp_label = CTkLabel(self, text=f"{self.temp}", font = ("Arial", 20, "bold"), text_color="#00ffcc")
        self.temp_label.pack(pady = (0, 5))

        self.cond_label = CTkLabel(self, text=self.condition, font = ("Arial", 16), text_color="#BEBE8E")
        self.cond_label.pack(pady = (0, 20))

        CTkButton(self, text = "Update", width=120, height=35, fg_color="#16213e", hover_color="#24324a", corner_radius=15, font= ("Arial", 12, "bold"), command=self.update).pack(pady = 10)
    def update(self):
        c = [ 
            ("Sunny", "☀️", "#ffd700", 22, 28),
            ("Cloudy", "☁️", "#cccccc", 18, 24),
            ("Rainy", "🌧️", "#4a90e2", 15, 20),
            ("Storm", "⛈️", "#9b59b6", 17, 22),
        ]
        cond,icon,color,temp_min,temp_max = random.choice(c)

        self.temp = random.randint(temp_min, temp_max)

        self.animate(self.temp_label, f"{self.temp}", "#00ffcc")
        self.animate(self.icon_label, icon, color)
        self.animate(self.cond_label, cond, "#a0a0a0")

        self.icon = icon
        self.condition = cond

    def animate(self, widget, new_text, color):
        def fade_out(a = 1.0):
            if a > 0:
                widget.configure(text_color=f"#{int(255*a):02x}{int(255*a):02x}{int(255*a):02x}")
                self.after(50, fade_out, a - 0.1)
            else:
                widget.configure(text=new_text, text_color=color)
                fade_in(0.0)
        def fade_in(a=0.0):
            if a < 1:
                r, g, b = [int(c, 16) for c in [color[1:3], color[3:5], color[5:7]]]
                widget.configure(text_color=f"#{int(r*a):02x}{int(g*a):02x}{int(b*a):02x}")
                self.after(20, fade_in, a + 0.1)

        fade_out()

if __name__ == "__main__":
    app = App()
    app.mainloop()
# (●ˇ∀ˇ●)     ᓚᘏᗢ