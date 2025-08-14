import tkinter as tk
from tkinter import ttk
import clips

def obtener_recomendacion():
    resultado_label.config(text="")
    genero = genero_combo.get()
    plataforma = plataforma_combo.get()
    
    env = clips.Environment()
    
    env.build('(deftemplate recomendacion (slot videojuego (type STRING)))')
    env.build('(deftemplate genero (slot tipo (type STRING)))')
    env.build('(deftemplate plataforma (slot tipo (type STRING)))')
    
    env.build('(defrule rule1 (genero (tipo "accion")) (plataforma (tipo "pc")) => (assert (recomendacion (videojuego "Call of Duty"))) (assert (recomendacion (videojuego "Doom Eternal"))) (assert (recomendacion (videojuego "Counter-Strike 2"))) (assert (recomendacion (videojuego "Battlefield 2042"))) (assert (recomendacion (videojuego "Apex Legends"))))')
    env.build('(defrule rule2 (genero (tipo "aventura")) (plataforma (tipo "pc")) => (assert (recomendacion (videojuego "Minecraft"))) (assert (recomendacion (videojuego "Red Dead Redemption 2"))) (assert (recomendacion (videojuego "The Witcher 3"))) (assert (recomendacion (videojuego "Stardew Valley"))) (assert (recomendacion (videojuego "Terraria"))))')
    env.build('(defrule rule3 (genero (tipo "deportes")) (plataforma (tipo "pc")) => (assert (recomendacion (videojuego "FIFA 24"))) (assert (recomendacion (videojuego "NBA 2K24"))) (assert (recomendacion (videojuego "F1 23"))) (assert (recomendacion (videojuego "Rocket League"))) (assert (recomendacion (videojuego "Football Manager 2024"))))')
    env.build('(defrule rule4 (genero (tipo "accion")) (plataforma (tipo "consola")) => (assert (recomendacion (videojuego "God of War"))) (assert (recomendacion (videojuego "Spider-Man 2"))) (assert (recomendacion (videojuego "The Last of Us Part II"))) (assert (recomendacion (videojuego "Horizon Forbidden West"))) (assert (recomendacion (videojuego "Devil May Cry 5"))))')
    env.build('(defrule rule5 (genero (tipo "aventura")) (plataforma (tipo "consola")) => (assert (recomendacion (videojuego "Super Mario Odyssey"))) (assert (recomendacion (videojuego "The Legend of Zelda: TOTK"))) (assert (recomendacion (videojuego "Ratchet & Clank"))) (assert (recomendacion (videojuego "Pokémon Scarlet"))) (assert (recomendacion (videojuego "Animal Crossing"))))')
    env.build('(defrule rule6 (genero (tipo "deportes")) (plataforma (tipo "consola")) => (assert (recomendacion (videojuego "NBA 2K24"))) (assert (recomendacion (videojuego "FIFA 24"))) (assert (recomendacion (videojuego "Mario Strikers"))) (assert (recomendacion (videojuego "MLB The Show 23"))) (assert (recomendacion (videojuego "Nintendo Sports"))))')
    
    env.assert_string(f'(genero (tipo "{genero}"))')
    env.assert_string(f'(plataforma (tipo "{plataforma}"))')
    
    env.run()
    
    recomendaciones = []
    for fact in env.facts():
        if fact.template.name == 'recomendacion':
            recomendaciones.append(fact['videojuego'])
    
    if recomendaciones:
        resultado_label.config(text=f"Recomendación: {', '.join(recomendaciones)}", foreground='#2E7D32')
    else:
        resultado_label.config(text="No hay recomendaciones para los criterios seleccionados", foreground='#C62828')

root = tk.Tk()
root.title("Recomendador de Videojuegos")
root.geometry("500x400")
root.configure(bg='#F5F5F5')

style = ttk.Style()
style.theme_use('clam')
style.configure('TFrame', background='#F5F5F5')
style.configure('TLabel', background='#F5F5F5', font=('Segoe UI', 10))
style.configure('TButton', font=('Segoe UI', 10, 'bold'))
style.configure('Header.TLabel', font=('Segoe UI', 14, 'bold'))
style.configure('Result.TLabel', font=('Segoe UI', 11))

main_frame = ttk.Frame(root, padding="20", style='TFrame')
main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=20, pady=20)

header_label = ttk.Label(main_frame, text="Sistema Experto de Recomendación", style='Header.TLabel')
header_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

ttk.Label(main_frame, text="Género:").grid(row=1, column=0, sticky=tk.W, pady=5)
genero_combo = ttk.Combobox(main_frame, values=["accion", "aventura", "deportes"], width=30)
genero_combo.grid(row=1, column=1, padx=5, pady=5, sticky=tk.W)
genero_combo.set("accion")

ttk.Label(main_frame, text="Plataforma:").grid(row=2, column=0, sticky=tk.W, pady=5)
plataforma_combo = ttk.Combobox(main_frame, values=["pc", "consola"], width=30)
plataforma_combo.grid(row=2, column=1, padx=5, pady=5, sticky=tk.W)
plataforma_combo.set("pc")

button_frame = ttk.Frame(main_frame)
button_frame.grid(row=4, column=0, columnspan=2, pady=20)

style.configure('Accent.TButton', background='#1976D2', foreground='white')
recomendacion_button = ttk.Button(
    button_frame,
    text="Obtener Recomendación",
    command=obtener_recomendacion,
    style='Accent.TButton',
    padding=(20, 10)
)
recomendacion_button.pack()

resultado_label = ttk.Label(main_frame, text="", style='Result.TLabel', wraplength=400)
resultado_label.grid(row=5, column=0, columnspan=2, pady=10)

root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)
main_frame.columnconfigure(1, weight=1)

root.mainloop()