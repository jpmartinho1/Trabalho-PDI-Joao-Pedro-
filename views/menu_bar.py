# pdi_studio/views/menu_bar.py

import tkinter as tk

class MenuBar:
    def __init__(self, root, controller):
        self.controller = controller
        self.menubar = tk.Menu(root)

        # --- Menu Arquivo ---
        file_menu = tk.Menu(self.menubar, tearoff=0)
        file_menu.add_command(label="Abrir", command=controller.open_image)
        file_menu.add_command(label="Salvar como...", command=controller.save_image)
        file_menu.add_command(label="Redefinir Imagem", command=controller.reset_image)
        file_menu.add_separator()
        file_menu.add_command(label="Sair", command=root.quit)
        self.menubar.add_cascade(label="Arquivo", menu=file_menu)

        # --- Menu Cores ---
        color_menu = tk.Menu(self.menubar, tearoff=0)
        color_menu.add_command(label="RGB (Original)", command=controller.reset_image) 
        color_menu.add_command(label="L (Tons de Cinza)", command=controller.apply_gray) 
        color_menu.add_command(label="RGBA", command=controller.apply_rgba)
        color_menu.add_separator()
        color_menu.add_command(label="HSV", command=controller.apply_hsv)
        color_menu.add_command(label="LAB", command=controller.apply_lab)
        color_menu.add_command(label="CMYK", command=controller.apply_cmyk)
        self.menubar.add_cascade(label="Cores", menu=color_menu)

        # --- Menu Filtros (NOVO) ---
        filter_menu = tk.Menu(self.menubar, tearoff=0)
        filter_menu.add_command(label="Detector de Bordas Canny", command=controller.apply_canny)
        filter_menu.add_separator()
        filter_menu.add_command(label="Detector de Bordas Sobel", command=controller.apply_sobel)
        filter_menu.add_command(label="Detector de Bordas Prewitt", command=controller.apply_prewitt)
        filter_menu.add_command(label="Detector de Bordas Laplaciano", command=controller.apply_laplace)
        self.menubar.add_cascade(label="Filtros", menu=filter_menu) # Adicionado

        # --- Menu Análise ---
        analysis_menu = tk.Menu(self.menubar, tearoff=0)
        analysis_menu.add_command(label="Equalizar histograma", command=controller.apply_equalization)
        self.menubar.add_cascade(label="Análise", menu=analysis_menu)

        # --- Menu Limiarização ---
        limiar_menu = tk.Menu(self.menubar, tearoff=0)
        limiar_menu.add_command(label="Global (Fixo 127)", command=controller.apply_global_fixed_threshold)
        limiar_menu.add_command(label="Método de Otsu", command=controller.apply_otsu_threshold)
        limiar_menu.add_command(label="Adaptativo (Média)", command=controller.apply_adaptive_threshold)
        self.menubar.add_cascade(label="Limiarização", menu=limiar_menu)

        # --- Menu Sobre ---
        about_menu = tk.Menu(self.menubar, tearoff=0)
        about_menu.add_command(label="Sobre", command=controller.show_about_dialog)
        self.menubar.add_cascade(label="Sobre", menu=about_menu)