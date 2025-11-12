# pdi_studio/views/histogram_canvas.py

import tkinter as tk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

class HistogramCanvas(tk.Frame):
    """
    Um widget Tkinter para exibir um histograma Matplotlib.
    Agora suporta comparação entre original e processado.
    """
    def __init__(self, parent, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        
        self.figure = Figure(figsize=(3, 2), dpi=100)
        self.figure.patch.set_facecolor('#333') 
        self.ax = self.figure.add_subplot(111)
        # Visual: fundo escuro e linhas claras (apenas visual)
        try:
            self.figure.patch.set_facecolor("#0f1115")
            self.ax.set_facecolor("#0b0f14")
            for spine in self.ax.spines.values():
                spine.set_color("#9ca3af")
            self.ax.tick_params(colors="#d1d5db")
            self.ax.yaxis.label.set_color("#e5e7eb")
            self.ax.xaxis.label.set_color("#e5e7eb")
        except Exception:
            pass
        
        self.canvas = FigureCanvasTkAgg(self.figure, self)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        self.init_plot()

    def init_plot(self):
        """Configura a aparência inicial do gráfico."""
        self.ax.clear()
        self.ax.set_facecolor('#111') 
        self.ax.set_title("Histograma", color="white", fontsize=10)
        self.ax.set_xlabel("Intensidade", color="white", fontsize=8)
        self.ax.set_ylabel("Pixels", color="white", fontsize=8)
        self.ax.tick_params(axis='both', which='major', labelsize=6, colors='white')
        self.ax.set_xlim(0, 255)
        self.ax.grid(True, linestyle='--', alpha=0.3)
        self.figure.tight_layout(pad=0.5)
        self.canvas.draw()

    def plot_histogram(self, hist_data_dict): # <- MODIFICADO
        """
        Plota os dados do histograma no canvas.
        """
        # Limpa o gráfico anterior
        self.ax.clear()
        self.ax.set_facecolor('#111')
        self.ax.set_xlabel("Intensidade", color="white", fontsize=8)
        self.ax.set_ylabel("Pixels", color="white", fontsize=8)
        self.ax.tick_params(axis='both', which='major', labelsize=6, colors='white')
        self.ax.set_xlim(0, 255)
        self.ax.grid(True, linestyle='--', alpha=0.3)
        
        if hist_data_dict is None:
            self.ax.set_title("Histograma", color="white", fontsize=10)
            self.figure.tight_layout(pad=0.5)
            self.canvas.draw()
            return

        # Pega os dados do dicionário
        is_grayscale = hist_data_dict["is_grayscale"]
        hist_proc_data = hist_data_dict["processed"]
        hist_orig_gray = hist_data_dict["original_gray"]
        
        all_hists = []

        if is_grayscale:
            # --- MODO TONS DE CINZA (Comparativo) ---
            self.ax.set_title("Histograma (Comparativo)", color="white", fontsize=10)
            
            # 1. Plota o histograma original (fundo, cinza claro)
            if hist_orig_gray is not None:
                self.ax.plot(hist_orig_gray, color='#888888', linewidth=1, label='Original (Intensidade)')
                self.ax.fill_between(range(256), hist_orig_gray.ravel(), color='#555555', alpha=0.5)
                all_hists.append(hist_orig_gray)

            # 2. Plota o histograma processado (frente, branco)
            hist_proc_gray = hist_proc_data[0] # Pega um dos canais B, G, R (são iguais)
            self.ax.plot(hist_proc_gray, color='white', linewidth=1.5, label='Processado')
            all_hists.append(hist_proc_gray)
            
            self.ax.legend(fontsize=7, facecolor='#333', labelcolor='white')

        else:
            # --- MODO COLORIDO (BGR) ---
            self.ax.set_title("Histograma (Colorido)", color="white", fontsize=10)
            hist_b, hist_g, hist_r = hist_proc_data

            # Plota os 3 canais
            self.ax.plot(hist_b, color='#0077FF', linewidth=1, label='Azul')
            self.ax.plot(hist_g, color='#00CC00', linewidth=1, label='Verde')
            self.ax.plot(hist_r, color='#FF3300', linewidth=1, label='Vermelho')
            
            all_hists = [hist_b, hist_g, hist_r]
            self.ax.legend(fontsize=7, facecolor='#333', labelcolor='white')

        
        # --- Configuração Comum de Limites ---
        if all_hists:
            full_hist_data = np.concatenate(all_hists)
            
            # Encontra o máximo ignorando o primeiro bin (preto puro)
            max_y_no_black = np.max(full_hist_data[1:])
            if max_y_no_black == 0: 
                 max_y = np.max(full_hist_data)
            else:
                max_y = max_y_no_black
            
            if max_y == 0: max_y = 1 
            self.ax.set_ylim(0, max_y * 1.1)
        
        self.figure.tight_layout(pad=0.5)
        self.canvas.draw()