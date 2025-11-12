# pdi_studio/views/image_panel.py

import tkinter as tk
from tkinter import ttk, Label

class ImagePanel:
    def __init__(self, root, controller):
        self.frame = ttk.Frame(root)
        self.controller = controller

        # --- Painel da Imagem Original (Esquerda) ---
        self.original_frame = ttk.Frame(self.frame, padding=5)
        self.original_frame.pack(side="left", fill="both", expand=True, padx=(0,0), pady=0)
        
        ttk.Label(self.original_frame, text="Original", font=("-size 10 -weight bold")).pack(pady=(0,5))
        self.original_label = Label(self.original_frame, bg="#0b0f14", cursor="crosshair")
        # O pack com fill/expand garante que o label preencha o frame
        self.original_label.pack(fill="both", expand=True) 

        # --- Separador Vertical ---
        ttk.Separator(self.frame, orient='vertical').pack(side='left', fill='y', padx=2)

        # --- Painel da Imagem Processada (Direita) ---
        self.processed_frame = ttk.Frame(self.frame, padding=5)
        self.processed_frame.pack(side="right", fill="both", expand=True, padx=(0,0), pady=0)

        ttk.Label(self.processed_frame, text="Processada", font=("-size 10 -weight bold")).pack(pady=(0,5))
        self.processed_label = Label(self.processed_frame, bg="#0b0f14", cursor="crosshair")
        self.processed_label.pack(fill="both", expand=True)
        
        # --- Bind dos Eventos ---
        self.original_label.bind("<Motion>", self.controller.on_image_hover)
        self.original_label.bind("<Leave>", self.controller.on_image_leave)
        self.processed_label.bind("<Motion>", self.controller.on_image_hover)
        self.processed_label.bind("<Leave>", self.controller.on_image_leave)

    def get_display_size(self):
        """
        Retorna o tamanho (largura, altura) de um dos painéis de exibição.
        Força o Tkinter a calcular o layout atual antes de perguntar o tamanho.
        """
        self.original_label.update_idletasks() # Garante que o tamanho está atualizado
        
        # Pega o tamanho do widget Label, subtraindo uma pequena borda
        width = self.original_label.winfo_width() - 2
        height = self.original_label.winfo_height() - 2
        
        # Fallback para o caso de a janela não estar desenhada
        if width <= 1: width = 600
        if height <= 1: height = 600
            
        return width, height

    def update_images(self, original_tk, processed_tk):
        if original_tk:
            self.original_label.config(image=original_tk)
            self.original_label.image = original_tk
        if processed_tk:
            self.processed_label.config(image=processed_tk)
            self.processed_label.image = processed_tk

    def update_processed_image(self, processed_tk):
        if processed_tk:
            self.processed_label.config(image=processed_tk)
            self.processed_label.image = processed_tk