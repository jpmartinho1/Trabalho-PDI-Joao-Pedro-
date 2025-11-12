# pdi_studio/views/view.py

import tkinter as tk
from views.menu_bar import MenuBar
from views.image_panel import ImagePanel
from views.control_panel import ControlPanel

class View:
    def __init__(self, root, controller):
        self.root = root
        self.controller = controller

        # Menu superior
        self.menu = MenuBar(self.root, controller)
        self.root.config(menu=self.menu.menubar)

        # Painéis
        self.image_panel = ImagePanel(self.root, controller) # <- MODIFICADO: passa o controller
        self.control_panel = ControlPanel(self.root)

        # Layout
        self.control_panel.frame.pack(side="right", fill="y")
        self.image_panel.frame.pack(side="left", fill="both", expand=True)

    def update_images(self, original_tk, processed_tk):
        self.image_panel.update_images(original_tk, processed_tk)

    def update_processed_image(self, processed_tk):
        self.image_panel.update_processed_image(processed_tk)

    def log_action(self, text):
        self.control_panel.add_log(text)

    def update_histogram(self, hist_data):
        self.control_panel.update_histogram(hist_data)
        
    def clear_histogram(self):
        self.control_panel.update_histogram(None)

    # --- Métodos do Inspetor (NOVOS) ---
    
    def update_pixel_inspector(self, info):
        """Delega a atualização do inspetor de pixel para o painel de controle."""
        self.control_panel.update_inspector(info)

    def clear_pixel_inspector(self):
        """Delega a limpeza do inspetor para o painel de controle."""
        self.control_panel.clear_inspector()