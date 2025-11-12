# pdi_studio/controllers/controller.py

from tkinter import Tk, filedialog, messagebox, ttk
from models.model import Model
from views.view import View
import sv_ttk
import sys

class Controller:
    def __init__(self):
        self.root = Tk()
        self.root.title("PDI Studio - Sistema Interativo de Processamento de Imagens - João Pedro Martinho")
        self.root.geometry("1600x900")
        sv_ttk.set_theme("dark")
        # --- Tema / Estilos Visuais (apenas visual; funcionalidades intactas) ---
        # Fundo base mais escuro e botões com destaque roxo/azulado
        try:
            self.root.configure(bg="#0f1115")
        except Exception:
            pass
        style = ttk.Style(self.root)
        # Garante um tema ttk consistente
        try:
            style.theme_use(style.theme_use())
        except Exception:
            pass
        # Backgrounds
        for elem in ("TFrame","TLabelframe","TNotebook","TNotebook.Tab"):
            try:
                style.configure(elem, background="#0f1115")
            except Exception:
                pass
        try:
            style.configure("TLabel", background="#0f1115", foreground="#e5e7eb")
        except Exception:
            pass
        # Botões padrão
        try:
            style.configure("TButton", foreground="#ffffff")
            style.map("TButton", background=[("!disabled", "#1f6feb"), ("active", "#2563eb")])
        except Exception:
            pass
        # Botão de destaque se usado no projeto
        try:
            style.configure("Accent.TButton", foreground="#ffffff")
            style.map("Accent.TButton", background=[("!disabled", "#7c3aed"), ("active", "#6d28d9")])
        except Exception:
            pass
        # Controles diversos
        try:
            style.configure("Horizontal.TScale", background="#0f1115")
            style.configure("TMenubutton", background="#0f1115", foreground="#e5e7eb")
            style.configure("TCombobox", fieldbackground="#111827", background="#0f1115", foreground="#e5e7eb")
            style.configure("Treeview", fieldbackground="#0b0f14", background="#0b0f14", foreground="#e5e7eb")
        except Exception:
            pass
    
        self.model = Model()
        self.view = View(self.root, controller=self)
        self._connect_control_panel_events()
        # Armazena o tamanho do display para o Inspetor de Pixel
        self.display_size = (1, 1)

    def run(self):
        self.root.mainloop()

    def _connect_control_panel_events(self):
        # ... (código existente, sem alteração) ...
        panel = self.view.control_panel
        panel.contraste_slider.config(command=lambda event: self.on_ajustes_change(panel.contraste_slider))
        panel.brilho_slider.config(command=lambda event: self.on_ajustes_change(panel.brilho_slider))
        panel.contraste_entry.bind("<Return>", lambda event: self.on_ajustes_change(panel.contraste_entry))
        panel.brilho_entry.bind("<Return>", lambda event: self.on_ajustes_change(panel.brilho_entry))
        if sys.platform != "darwin":
            panel.contraste_entry.bind("<FocusOut>", lambda event: self.on_ajustes_change(panel.contraste_entry))
            panel.brilho_entry.bind("<FocusOut>", lambda event: self.on_ajustes_change(panel.brilho_entry))
        panel.btn_aplicar_ajustes.config(command=self.apply_slider_changes)
        panel.btn_resetar_ajustes.config(command=self.reset_slider_changes)
        panel.btn_equalizar.config(command=self.apply_equalization)
        panel.limiar_slider.config(command=lambda event: self.on_limiar_change(panel.limiar_slider))
        panel.limiar_entry.bind("<Return>", lambda event: self.on_limiar_change(panel.limiar_entry))
        if sys.platform != "darwin":
            panel.limiar_entry.bind("<FocusOut>", lambda event: self.on_limiar_change(panel.limiar_entry))
        panel.btn_aplicar_limiar.config(command=self.apply_limiar_slider)
        panel.btn_resetar_limiar.config(command=self.reset_limiar_slider)
        panel.btn_aplicar_otsu.config(command=self.apply_otsu_threshold)
        panel.btn_aplicar_adaptativo.config(command=self.apply_adaptive_threshold)
        panel.btn_aplicar_multi.config(command=self.apply_multi_threshold)


    # ========== Helper de Atualização (MODIFICADO) ==========
    
    def _update_view(self, log_message):
        original_cv = self.model.original
        processed_cv = self.model.image
        if original_cv is None or processed_cv is None:
            return

        # 1. Pega o tamanho do contêiner da View
        target_w, target_h = self.view.image_panel.get_display_size()
        self.display_size = (target_w, target_h) # Salva para o inspetor de pixel

        # 2. Pede ao Model para redimensionar E converter
        original_tk = self.model.get_resized_tk_image(original_cv, target_w, target_h)
        processed_tk = self.model.get_resized_tk_image(processed_cv, target_w, target_h)

        # 3. Exibe as imagens redimensionadas
        self.view.update_images(original_tk, processed_tk)
        
        # O resto da função (histograma, log, sliders)
        hist_data = self.model.get_histogram_data()
        self.view.update_histogram(hist_data)
        self.view.log_action(log_message)
        self.view.control_panel.reset_sliders()
        self.view.control_panel.reset_limiar_slider()

    # ========== Métodos de Arquivo ==========
    def open_image(self):
        path = filedialog.askopenfilename(
            title="Selecione uma imagem",
            filetypes=[("Arquivos de imagem", "*.png;*.jpg;*.jpeg;*.bmp")]
        )
        if path:
            if self.model.load_image(path):
                self._update_view(f"Imagem carregada: {path.split('/')[-1]}")
            else:
                messagebox.showerror("Erro", f"Não foi possível carregar a imagem: {path}")

    # ... (save_image, reset_image, show_about_dialog - sem alteração) ...
    def save_image(self):
        if self.model.image is None:
            messagebox.showwarning("Aviso", "Nenhuma imagem carregada.")
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg"), ("BMP", "*.bmp")]
        )
        if path:
            self.model.save_image(path)
            self.view.log_action(f"Imagem salva em: {path.split('/')[-1]}")
    def reset_image(self):
        if not self.model.reset_image():
            messagebox.showwarning("Aviso", "Nenhuma imagem original para redefinir.")
            return
        self._update_view("Imagem redefinida para o original (RGB).")
        if self.model.image is None:
            self.view.clear_histogram()
    def show_about_dialog(self):
        messagebox.showinfo(
            "Sobre o PDI Studio",
            "PDI Studio \n\n"
            "Sistema desenvoldido para a disciplina: Processamento Digital de Imagens.\n"
            "Baseado no conteudo das aulas e pesquisas em fontes diversificadas.\n"
        )

    # ========== Métodos de Filtros e Cores (MODIFICADO) ==========
    # Todas as funções 'apply' agora chamam _update_view
    
    def apply_gray(self):
        if self.model.image is None: return
        self.model.convert_to_gray()
        self._update_view("Conversão para L (Tons de Cinza) aplicada.")
    def apply_equalization(self):
        if self.model.image is None: return
        self.model.equalize_histogram()
        self._update_view("Equalização de histograma aplicada.")
    def apply_hsv(self):
        if self.model.image is None: return
        self.model.convert_to_hsv()
        self._update_view("Conversão para HSV aplicada.")
    def apply_lab(self):
        if self.model.image is None: return
        self.model.convert_to_lab()
        self._update_view("Conversão para LAB aplicada.")
    def apply_cmyk(self):
        if self.model.image is None: return
        self.model.convert_to_cmyk()
        self._update_view("Conversão para CMYK aplicada.")
    def apply_rgba(self):
        if self.model.image is None: return
        self.model.convert_to_rgba()
        self._update_view("Conversão para RGBA aplicada.")
    def apply_sobel(self):
        if self.model.image is None: return
        self.model.apply_sobel()
        self._update_view("Filtro Detector de Bordas Sobel aplicado.")
    def apply_prewitt(self):
        if self.model.image is None: return
        self.model.apply_prewitt()
        self._update_view("Filtro Detector de Bordas Prewitt aplicado.")
    def apply_laplace(self):
        if self.model.image is None: return
        self.model.apply_laplace()
        self._update_view("Filtro Detector de Bordas Laplaciano aplicado.")
    def apply_canny(self):
        if self.model.image is None: return
        self.model.apply_canny()
        self._update_view("Filtro Detector de Bordas Canny aplicado.")

        
    # ========== Handlers Unificados para Sliders/Entries (MODIFICADO) ==========
    
    def _run_preview(self, preview_function, *args):
        """Helper central para previews, com redimensionamento."""
        if self.model.image is None: return
        
        # 1. Chama a função de preview do model (ex: preview_brightness_contrast)
        preview_cv = preview_function(*args) # Recebe imagem cv2
        
        # 2. Pega o tamanho do display
        target_w, target_h = self.view.image_panel.get_display_size()
        
        # 3. Pede ao model para redimensionar E converter
        preview_tk = self.model.get_resized_tk_image(preview_cv, target_w, target_h)
        
        if preview_tk:
            self.view.update_processed_image(preview_tk) # Atualiza só o painel processado
    
    
    def on_ajustes_change(self, event_widget_or_value=None):
        if self.model.image is None: return
        if event_widget_or_value is None: return
        contraste, brilho = self.view.control_panel.get_ajustes_values()
        self.view.control_panel.set_ajustes_values(contraste, brilho)
        # Chama o helper de preview
        self._run_preview(self.model.preview_brightness_contrast, contraste, brilho)

    def apply_slider_changes(self):
        if self.model.image is None: return
        contraste, brilho = self.view.control_panel.get_ajustes_values()
        self.model.apply_brightness_contrast(contraste, brilho)
        log = f"Brilho ({int(brilho)}) e Contraste ({contraste:.2f}) aplicados."
        self._update_view(log) # _update_view cuida de TUDO

    def reset_slider_changes(self):
        if self.model.image is None: return
        self.view.control_panel.reset_sliders()
        # Pega a imagem processada ATUAL (sem preview) e redimensiona
        target_w, target_h = self.view.image_panel.get_display_size()
        processed_tk = self.model.get_resized_tk_image(self.model.image, target_w, target_h)
        self.view.update_processed_image(processed_tk)

    # --- Handlers de Limiar (MODIFICADO) ---
    def on_limiar_change(self, event_widget_or_value=None):
        if self.model.image is None: return
        if event_widget_or_value is None: return
        valor = self.view.control_panel.get_limiar_value()
        self.view.control_panel.set_limiar_value(valor)
        # Chama o helper de preview
        self._run_preview(self.model.preview_global_threshold, valor)
            
    def apply_limiar_slider(self):
        if self.model.image is None: return
        valor = self.view.control_panel.get_limiar_value()
        self.model.apply_global_threshold(valor)
        self._update_view(f"Limiar Global ({valor}) aplicado.")

    def reset_limiar_slider(self):
        if self.model.image is None: return
        self.view.control_panel.reset_limiar_slider()
        # Pega a imagem processada ATUAL (sem preview) e redimensiona
        target_w, target_h = self.view.image_panel.get_display_size()
        processed_tk = self.model.get_resized_tk_image(self.model.image, target_w, target_h)
        self.view.update_processed_image(processed_tk)

    # ... (apply_global_fixed_threshold, otsu, adaptive, multi - sem alteração na lógica) ...
    def apply_global_fixed_threshold(self):
        if self.model.image is None: return
        self.model.apply_global_threshold(127)
        self._update_view("Limiar Global Fixo (127) aplicado.")
    def apply_otsu_threshold(self):
        if self.model.image is None: return
        self.model.apply_otsu_threshold()
        self._update_view("Limiarização de Otsu aplicada.")
    def apply_adaptive_threshold(self):
        if self.model.image is None: return
        self.model.apply_adaptive_threshold()
        self._update_view("Limiarização Adaptativa (Média) aplicada.")
    def apply_multi_threshold(self):
        if self.model.image is None: return
        niveis = self.view.control_panel.get_multi_niveis_value()
        self.model.apply_multi_threshold(niveis)
        self._update_view(f"Limiarização de {niveis} níveis aplicada.")
        
    # --- Métodos do Inspetor (MODIFICADO para escalar coordenadas) ---
    def _scale_pixel_coords(self, x, y):
        """Converte coordenadas (x,y) da tela para coordenadas da imagem original."""
        if self.model.original is None:
            return None, None
            
        # Pega os tamanhos
        orig_h, orig_w = self.model.original.shape[:2]
        disp_w, disp_h = self.display_size # Tamanho do contêiner
        
        # Calcula a proporção de exibição (a mesma usada em _resize_to_fit)
        ratio = min(disp_w / orig_w, disp_h / orig_h)
        
        if ratio >= 1.0: # Imagem não foi redimensionada (é menor que o contêiner)
            return x, y
            
        # Calcula o tamanho real da imagem exibida
        new_w = int(orig_w * ratio)
        new_h = int(orig_h * ratio)
        
        # Calcula o "preenchimento" (espaço vazio) no contêiner
        # (Assumindo que a imagem está centralizada, mas por enquanto vamos assumir canto superior esquerdo)
        # TODO: Adicionar centralização se o `Label` centralizar a imagem
        
        # Escala as coordenadas do mouse (x, y) de volta para o tamanho original
        scaled_x = int(x / ratio)
        scaled_y = int(y / ratio)
        
        return scaled_x, scaled_y

    def on_image_hover(self, event):
        if self.model.original is None: return
        
        # 1. Pega as coordenadas (x,y) do mouse na TELA (redimensionada)
        x, y = event.x, event.y
        
        # 2. Converte as coordenadas da tela para as coordenadas da IMAGEM ORIGINAL
        scaled_x, scaled_y = self._scale_pixel_coords(x, y)
        if scaled_x is None: return

        # 3. Pede ao Model o pixel nas coordenadas da imagem original
        pixel_info = self.model.get_pixel_values(scaled_x, scaled_y)
        
        if pixel_info:
            # Atualiza o display com as coordenadas da IMAGEM (scaled_x, scaled_y)
            pixel_info['x'] = scaled_x
            pixel_info['y'] = scaled_y
            self.view.update_pixel_inspector(pixel_info)
        else:
            self.view.clear_pixel_inspector()

    def on_image_leave(self, event):
        self.view.clear_pixel_inspector()