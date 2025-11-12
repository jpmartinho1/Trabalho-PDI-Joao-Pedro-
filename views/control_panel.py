# pdi_studio/views/control_panel.py

import tkinter as tk
from tkinter import ttk, scrolledtext
from views.histogram_canvas import HistogramCanvas
import sys

class ControlPanel:
    def __init__(self, root):
        self.frame = ttk.Frame(root, width=320, padding=5)
        self.frame.pack_propagate(False)
        self._root = root

        self.histogram_canvas = HistogramCanvas(self.frame, height=220)
        self.histogram_canvas.pack(side="bottom", fill="x", pady=(10, 0))

        self.notebook = ttk.Notebook(self.frame)
        self.notebook.pack(fill="both", expand=True)

        self._create_ajustes_tab()
        self._create_limiar_tab()
        self._create_info_tab()

    # --- Criação das Abas ---
    def _create_ajustes_tab(self):
        tab_ajustes = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(tab_ajustes, text='Ajustes')
        
        # --- Frame Brilho/Contraste ---
        ajustes_frame = ttk.LabelFrame(tab_ajustes, text="Brilho e Contraste", padding=10)
        ajustes_frame.pack(fill="x", ipady=5)

        # Contraste (Label, Slider + Entry)
        self.label_contraste = ttk.Label(ajustes_frame, text="Contraste (1.0)")
        self.label_contraste.pack()
        contraste_container = ttk.Frame(ajustes_frame)
        contraste_container.pack(fill="x", padx=5)
        self.contraste_slider = ttk.Scale(
            contraste_container, from_=0.1, to=3.0, orient="horizontal", value=1.0
        )
        self.contraste_slider.pack(side="left", fill="x", expand=True)
        vcmd_float = (self._root.register(self._validate_float), '%P')
        self.contraste_entry = ttk.Entry(contraste_container, width=5, validate='key', validatecommand=vcmd_float)
        self.contraste_entry.pack(side="right", padx=(5,0))
        self.contraste_entry.insert(0, "1.0")

        # Brilho (Label, Slider + Entry)
        self.label_brilho = ttk.Label(ajustes_frame, text="Brilho (0)")
        self.label_brilho.pack(pady=(5,0))
        brilho_container = ttk.Frame(ajustes_frame)
        brilho_container.pack(fill="x", padx=5)
        self.brilho_slider = ttk.Scale(
            brilho_container, from_=-100, to=100, orient="horizontal", value=0
        )
        self.brilho_slider.pack(side="left", fill="x", expand=True)
        vcmd_int = (self._root.register(self._validate_int), '%P')
        self.brilho_entry = ttk.Entry(brilho_container, width=5, validate='key', validatecommand=vcmd_int)
        self.brilho_entry.pack(side="right", padx=(5,0))
        self.brilho_entry.insert(0, "0")

        # Botões Aplicar/Resetar Brilho/Contraste
        botoes_ajustes_frame = ttk.Frame(ajustes_frame)
        botoes_ajustes_frame.pack(pady=10)
        self.btn_resetar_ajustes = ttk.Button(botoes_ajustes_frame, text="Resetar Ajustes") # Nome mais específico
        self.btn_resetar_ajustes.pack(side="left", padx=5)
        self.btn_aplicar_ajustes = ttk.Button(botoes_ajustes_frame, text="Aplicar Ajustes", style='Accent.TButton') # Nome mais específico
        self.btn_aplicar_ajustes.pack(side="right", padx=5)

        # --- Frame Equalização (NOVO, dentro da mesma aba) ---
        equalizacao_frame = ttk.LabelFrame(tab_ajustes, text="Histograma", padding=10)
        equalizacao_frame.pack(fill="x", ipady=5, pady=(10, 0)) # Espaçamento acima

        # Botão Equalizar
        self.btn_equalizar = ttk.Button(equalizacao_frame, text="Equalizar Histograma")
        self.btn_equalizar.pack(fill='x', padx=5, pady=5)
        # O comando será conectado no Controller

    def _create_limiar_tab(self):
        tab_limiar = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(tab_limiar, text='Limiarização')
        limiar_global_frame = ttk.LabelFrame(tab_limiar, text="Limiar Global", padding=10)
        limiar_global_frame.pack(fill="x", ipady=5)
        self.label_limiar = ttk.Label(limiar_global_frame, text="Limiar Global (127)")
        self.label_limiar.pack()
        limiar_container = ttk.Frame(limiar_global_frame)
        limiar_container.pack(fill="x", padx=5)
        self.limiar_slider = ttk.Scale(
            limiar_container, from_=0, to=255, orient="horizontal", value=127
        )
        self.limiar_slider.pack(side="left", fill="x", expand=True)
        vcmd_int = (self._root.register(self._validate_int), '%P')
        self.limiar_entry = ttk.Entry(limiar_container, width=5, validate='key', validatecommand=vcmd_int)
        self.limiar_entry.pack(side="right", padx=(5,0))
        self.limiar_entry.insert(0, "127")
        botoes_limiar_g = ttk.Frame(limiar_global_frame)
        botoes_limiar_g.pack(pady=10)
        self.btn_resetar_limiar = ttk.Button(botoes_limiar_g, text="Resetar")
        self.btn_resetar_limiar.pack(side="left", padx=5)
        self.btn_aplicar_limiar = ttk.Button(botoes_limiar_g, text="Aplicar", style='Accent.TButton')
        self.btn_aplicar_limiar.pack(side="right", padx=5)
        limiar_auto_frame = ttk.LabelFrame(tab_limiar, text="Métodos Automáticos", padding=10)
        limiar_auto_frame.pack(fill="x", ipady=5, pady=10)
        self.btn_aplicar_otsu = ttk.Button(limiar_auto_frame, text="Aplicar Otsu")
        self.btn_aplicar_otsu.pack(fill="x", padx=5)
        self.btn_aplicar_adaptativo = ttk.Button(limiar_auto_frame, text="Aplicar Adaptativo")
        self.btn_aplicar_adaptativo.pack(fill="x", padx=5, pady=(5,0))
        multi_frame = ttk.LabelFrame(tab_limiar, text="Multissegmentação", padding=10)
        multi_frame.pack(fill="x", ipady=5)
        multi_container = ttk.Frame(multi_frame)
        multi_container.pack()
        ttk.Label(multi_container, text="Níveis:").pack(side="left", padx=(5,2))
        self.multi_niveis_combo = ttk.Combobox(
            multi_container, values=[2, 4, 8, 16], width=5, state="readonly"
        )
        self.multi_niveis_combo.set(4)
        self.multi_niveis_combo.pack(side="left", padx=2)
        self.btn_aplicar_multi = ttk.Button(multi_container, text="Aplicar Níveis")
        self.btn_aplicar_multi.pack(side="right", padx=5)

    def _create_info_tab(self):
        tab_info = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(tab_info, text='Info')
        inspector_frame = ttk.LabelFrame(tab_info, text="Inspetor de Pixel", padding=10)
        inspector_frame.pack(fill="x", ipady=5)
        self.lbl_pixel_xy = ttk.Label(inspector_frame, text="X: --, Y: --")
        self.lbl_pixel_xy.pack(anchor="w", padx=5)
        self.lbl_pixel_orig = ttk.Label(inspector_frame, text="Original (BGR): --, --, --")
        self.lbl_pixel_orig.pack(anchor="w", padx=5)
        self.lbl_pixel_proc = ttk.Label(inspector_frame, text="Processada (BGR): --, --, --")
        self.lbl_pixel_proc.pack(anchor="w", padx=5)
        log_frame = ttk.LabelFrame(tab_info, text="Histórico de Ações", padding=10)
        log_frame.pack(fill="both", expand=True, pady=(10, 0))
        self.log_area = scrolledtext.ScrolledText(log_frame, width=35, height=10, relief="flat")
        self.log_area.pack(fill="both", expand=True)

    # --- Funções de Validação ---
    def _validate_float(self, P):
        if P == "" or P == "-": return True
        if P.count('.') > 1: return False
        if P.count('-') > 1 or (P.count('-') == 1 and P[0] != '-'): return False
        try:
            float(P)
            return True
        except ValueError:
            return False

    def _validate_int(self, P):
        if P == "" or P == "-": return True
        if P.count('-') > 1 or (P.count('-') == 1 and P[0] != '-'): return False
        try:
            int(P)
            return True
        except ValueError:
            return False

    # --- Métodos Públicos (Simplificados) ---

    def add_log(self, text):
        self.log_area.insert(tk.END, f"> {text}\n")
        self.log_area.see(tk.END)

    def update_histogram(self, hist_data):
        self.histogram_canvas.plot_histogram(hist_data)

    def reset_sliders(self):
        """Reseta APENAS os widgets de brilho/contraste para o padrão."""
        self.set_ajustes_values(1.0, 0)

    def get_ajustes_values_from_event(self, event_widget):
        """Lê o valor do widget que disparou o evento (Slider ou Entry)."""
        if event_widget == self.contraste_slider or event_widget == self.contraste_entry:
            try: contraste = float(self.contraste_entry.get())
            except ValueError: contraste = self.contraste_slider.get()
            brilho = self.get_ajustes_values()[1] # Pega o outro valor
        elif event_widget == self.brilho_slider or event_widget == self.brilho_entry:
            contraste = self.get_ajustes_values()[0] # Pega o outro valor
            try: brilho = int(self.brilho_entry.get())
            except ValueError: brilho = int(self.brilho_slider.get())
        else: # Fallback (caso inesperado)
             contraste = self.contraste_slider.get()
             brilho = int(self.brilho_slider.get())
             
        # Clamp dos valores lidos
        contraste = max(0.1, min(3.0, contraste))
        brilho = max(-100, min(100, brilho))
        
        return contraste, brilho

    def get_ajustes_values(self):
        """Lê os valores ATUAIS dos sliders."""
        return self.contraste_slider.get(), int(self.brilho_slider.get())

    def set_ajustes_values(self, contraste, brilho):
        """Atualiza sliders, entries e labels de brilho/contraste."""
        contraste = max(0.1, min(3.0, contraste))
        brilho = max(-100, min(100, brilho))
        
        # --- Evita disparar command do slider ---
        contraste_cmd = self.contraste_slider.cget('command')
        brilho_cmd = self.brilho_slider.cget('command')
        self.contraste_slider.config(command="")
        self.brilho_slider.config(command="")
        
        self.contraste_slider.set(contraste)
        self.brilho_slider.set(brilho)

        # Reconecta command (APÓS o set)
        self.contraste_slider.config(command=contraste_cmd)
        self.brilho_slider.config(command=brilho_cmd)
        # --- Fim ---

        self.contraste_entry.delete(0, tk.END)
        self.contraste_entry.insert(0, f"{contraste:.2f}")
        self.brilho_entry.delete(0, tk.END)
        self.brilho_entry.insert(0, str(int(brilho)))
        
        self.label_contraste.config(text=f"Contraste ({contraste:.2f})")
        self.label_brilho.config(text=f"Brilho ({int(brilho)})")

    def reset_limiar_slider(self):
        """Reseta APENAS os widgets de limiar para o padrão."""
        self.set_limiar_value(127)

    def get_limiar_value_from_event(self, event_widget):
        """Lê o valor do widget que disparou o evento (Slider ou Entry)."""
        if event_widget == self.limiar_slider:
             valor = int(self.limiar_slider.get())
        else: # self.limiar_entry
            try: valor = int(self.limiar_entry.get())
            except ValueError: valor = int(self.limiar_slider.get())
            
        # Clamp
        valor = max(0, min(255, valor))
        return valor

    def get_limiar_value(self):
         """Lê o valor ATUAL do slider."""
         return int(self.limiar_slider.get())

    def set_limiar_value(self, valor):
        """Atualiza slider, entry e label de limiar."""
        valor = max(0, min(255, valor))
        
        # --- Evita disparar command do slider ---
        limiar_cmd = self.limiar_slider.cget('command')
        self.limiar_slider.config(command="")
        
        self.limiar_slider.set(valor)
        
        # Reconecta command
        self.limiar_slider.config(command=limiar_cmd)
        # --- Fim ---

        self.limiar_entry.delete(0, tk.END)
        self.limiar_entry.insert(0, str(int(valor)))
        
        self.label_limiar.config(text=f"Limiar Global ({int(valor)})")

    def get_multi_niveis_value(self):
        try:
            return int(self.multi_niveis_combo.get())
        except ValueError:
            return 4

    def update_inspector(self, info):
        self.lbl_pixel_xy.config(text=f"X: {info['x']}, Y: {info['y']}")
        orig_tuple = info['orig']
        proc_tuple = info['proc']
        orig_str = f"({int(orig_tuple[0])}, {int(orig_tuple[1])}, {int(orig_tuple[2])})"
        proc_str = f"({int(proc_tuple[0])}, {int(proc_tuple[1])}, {int(proc_tuple[2])})"
        self.lbl_pixel_orig.config(text=f"Original (BGR): {orig_str}")
        self.lbl_pixel_proc.config(text=f"Processada (BGR): {proc_str}")

    def clear_inspector(self):
        self.lbl_pixel_xy.config(text="X: --, Y: --")
        self.lbl_pixel_orig.config(text="Original (BGR): --, --, --")
        self.lbl_pixel_proc.config(text="Processada (BGR): --, --, --")
        
        