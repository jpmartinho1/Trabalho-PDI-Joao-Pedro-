# pdi_studio/models/model.py

import cv2
from PIL import Image, ImageTk
import numpy as np
from models.color_model import ColorModel
from models.histogram_model import HistogramModel
from models.threshold_model import ThresholdModel
from models.filter_model import FilterModel

class Model:
    def __init__(self):
        self.image = None
        self.original = None
        self.color_model = ColorModel()
        self.histogram_model = HistogramModel()
        self.threshold_model = ThresholdModel()
        self.filter_model = FilterModel()

    # --- Nova Função Helper de Redimensionamento ---
    def _resize_to_fit(self, image, target_w, target_h):
        """
        Redimensiona uma imagem cv2 para caber em target_w, target_h
        mantendo a proporção.
        """
        if image is None:
            return None
        
        img_h, img_w = image.shape[:2]
        
        # Calcula a proporção
        ratio_w = target_w / img_w
        ratio_h = target_h / img_h
        # Usa a menor proporção para garantir que a imagem caiba
        ratio = min(ratio_w, ratio_h)
        
        # Se a imagem já for menor que o contêiner, não amplia
        if ratio >= 1.0:
            return image
            
        new_w = int(img_w * ratio)
        new_h = int(img_h * ratio)
        
        return cv2.resize(image, (new_w, new_h), interpolation=cv2.INTER_AREA)

    def load_image(self, path):
        img = cv2.imread(path, cv2.IMREAD_COLOR)
        if img is None:
            img = cv2.imread(path, cv2.IMREAD_UNCHANGED)
            if img.ndim == 2:
                img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
            elif img.shape[2] == 4:
                img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        
        self.image = img
        self.original = self.image.copy()
        return True # Retorna sucesso

    def save_image(self, path):
        if self.image is not None:
            cv2.imwrite(path, self.image)

    def reset_image(self):
        if self.original is not None:
            self.image = self.original.copy()
            return True
        return False

    # --- Funções de Processamento (agora retornam cv2) ---

    def convert_to_gray(self):
        if self.image is None: return None
        gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
        self.image = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
        return self.image # Retorna cv2

    def equalize_histogram(self):
        if self.image is None: return None
        self.image = self.histogram_model.equalize_histogram(self.image)
        return self.image # Retorna cv2

    def convert_to_hsv(self):
        if self.image is None: return None
        self.image = self.color_model.to_hsv(self.image)
        return self.image # Retorna cv2
    
    def convert_to_lab(self):
        if self.image is None: return None
        self.image = self.color_model.to_lab(self.image)
        return self.image # Retorna cv2

    def convert_to_cmyk(self):
        if self.image is None: return None
        self.image = self.color_model.to_cmyk(self.image)
        return self.image # Retorna cv2
        
    def convert_to_rgba(self):
        if self.image is None: return None
        self.image = self.color_model.to_rgba(self.image)
        return self.image # Retorna cv2

    def preview_brightness_contrast(self, alpha, beta):
        if self.image is None: return None
        # Preview NUNCA salva em self.image
        result = self.histogram_model.apply_brightness_contrast(self.image, alpha, beta)
        return result # Retorna cv2

    def apply_brightness_contrast(self, alpha, beta):
        if self.image is None: return None
        self.image = self.histogram_model.apply_brightness_contrast(self.image, alpha, beta)
        return self.image # Retorna cv2

    def preview_global_threshold(self, threshold_value):
        if self.image is None: return None
        result = self.threshold_model.apply_global_threshold(self.image, threshold_value)
        return result # Retorna cv2

    def apply_global_threshold(self, threshold_value):
        if self.image is None: return None
        self.image = self.threshold_model.apply_global_threshold(self.image, threshold_value)
        return self.image # Retorna cv2
        
    def apply_otsu_threshold(self):
        if self.image is None: return None
        self.image = self.threshold_model.apply_otsu_threshold(self.image)
        return self.image # Retorna cv2

    def apply_adaptive_threshold(self):
        if self.image is None: return None
        self.image = self.threshold_model.apply_adaptive_threshold(self.image)
        return self.image # Retorna cv2

    def apply_multi_threshold(self, levels):
        if self.image is None: return None
        self.image = self.threshold_model.apply_multi_threshold(self.image, levels)
        return self.image # Retorna cv2
    
    def apply_sobel(self):
        if self.image is None: return None
        self.image = self.filter_model.apply_sobel(self.image)
        return self.image # Retorna cv2
        
    def apply_prewitt(self):
        if self.image is None: return None
        self.image = self.filter_model.apply_prewitt(self.image)
        return self.image # Retorna cv2
        
    def apply_laplace(self):
        if self.image is None: return None
        self.image = self.filter_model.apply_laplace(self.image)
        return self.image # Retorna cv2
        
    def apply_canny(self):
        if self.image is None: return None
        self.image = self.filter_model.apply_canny(self.image)
        return self.image # Retorna cv2

    # ... (get_histogram_data e get_pixel_values - sem alteração) ...
    def get_histogram_data(self):
        if self.image is None or self.original is None:
            return None
        hist_proc_data = self.histogram_model.calculate_histogram(self.image)
        b, g, r = cv2.split(self.image)
        is_grayscale = (cv2.countNonZero(cv2.absdiff(b, g)) == 0 and cv2.countNonZero(cv2.absdiff(g, r)) == 0)
        hist_orig_gray = None
        if is_grayscale:
            original_gray = cv2.cvtColor(self.original, cv2.COLOR_BGR2GRAY)
            hist_orig_gray = self.histogram_model.calculate_histogram(original_gray)[0] 
        else:
             original_gray = cv2.cvtColor(self.original, cv2.COLOR_BGR2GRAY)
             hist_orig_gray = self.histogram_model.calculate_histogram(original_gray)[0]
        return {
            "processed": hist_proc_data,
            "original_gray": hist_orig_gray,
            "is_grayscale": is_grayscale
        }
    def get_pixel_values(self, x, y):
        if self.original is None:
            return None
        # Precisamos pegar o tamanho da imagem redimensionada, não da original
        # Isso se torna um problema... o controller terá que escalar as coordenadas (x,y)
        # Vamos adiar isso. Por enquanto, o inspetor de pixel vai funcionar com base na
        # imagem original não redimensionada, o que pode dar coordenadas erradas.
        # CORREÇÃO: Vamos redimensionar a imagem ANTES de inspecionar.
        # ... (Deixa como está por enquanto, corrigiremos o inspetor depois)
        img_h, img_w, _ = self.original.shape
        if not (0 <= y < img_h and 0 <= x < img_w):
            return None
        orig_pixel = tuple(self.original[y, x])
        proc_pixel = tuple(self.image[y, x])
        return {
            'x': x,
            'y': y,
            'orig': orig_pixel,
            'proc': proc_pixel
        }

    # --- Conversão (Agora só converte, não redimensiona) ---
    def to_tk_image(self, cv_image):
        if cv_image is None:
            return None
        if cv_image.ndim == 2:
            rgb = cv2.cvtColor(cv_image, cv2.COLOR_GRAY2RGB)
        elif cv_image.shape[2] == 4:
            rgb = cv2.cvtColor(cv_image, cv2.COLOR_BGRA2RGBA)
        else:
            rgb = cv2.cvtColor(cv_image, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(rgb)
        return ImageTk.PhotoImage(img)

    # --- Nova Função de Redimensionamento e Conversão ---
    def get_resized_tk_image(self, cv_image, target_w, target_h):
        """Redimensiona e converte uma imagem cv2 para PhotoImage."""
        resized_cv = self._resize_to_fit(cv_image, target_w, target_h)
        return self.to_tk_image(resized_cv)