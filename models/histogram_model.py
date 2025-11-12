# pdi_studio/models/histogram_model.py

import cv2
import numpy as np

class HistogramModel:
    """
    Contém a lógica para análise e processamento de histogramas.
    """
    
    def calculate_histogram(self, bgr_or_gray_image):
        """
        Calcula o histograma. Lida com imagens BGR (3D) ou Cinza (2D).
        Retorna (hist_b, hist_g, hist_r). Se for cinza, os 3 são iguais.
        """
        if bgr_or_gray_image.ndim == 2:
            # Imagem em tons de cinza (2D)
            hist = cv2.calcHist([bgr_or_gray_image], [0], None, [256], [0, 256])
            return (hist, hist, hist) # Retorna o mesmo histograma para os 3 canais
        else:
            # Imagem colorida BGR (3D)
            hist_b = cv2.calcHist([bgr_or_gray_image], [0], None, [256], [0, 256])
            hist_g = cv2.calcHist([bgr_or_gray_image], [1], None, [256], [0, 256])
            hist_r = cv2.calcHist([bgr_or_gray_image], [2], None, [256], [0, 256])
            return (hist_b, hist_g, hist_r)

    def equalize_histogram(self, bgr_image):
        """
        Aplica a equalização de histograma.
        RETORNA: Imagem BGR de 3 canais.
        """
        # Converte para tons de cinza para aplicar a equalização
        gray = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2GRAY)
        
        # Aplica a equalização
        equalized = cv2.equalizeHist(gray)
        
        # Converte de volta para BGR (3 canais) para seguir a "Regra de Ouro"
        return cv2.cvtColor(equalized, cv2.COLOR_GRAY2BGR)

    def apply_brightness_contrast(self, bgr_image, alpha, beta):
        """
        Aplica brilho (beta) e contraste (alpha) a uma imagem.
        Funciona em BGR (3D) ou Cinza (2D).
        """
        if bgr_image is None:
            return None
        return cv2.convertScaleAbs(bgr_image, alpha=alpha, beta=beta)