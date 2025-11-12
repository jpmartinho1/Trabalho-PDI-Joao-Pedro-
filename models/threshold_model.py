# pdi_studio/models/threshold_model.py

import cv2
import numpy as np

class ThresholdModel:
    """
    Contém a lógica para todas as operações de limiarização.
    Regra: TODAS as funções retornam uma imagem BGR de 3 canais.
    """

    def _to_gray(self, bgr_image):
        """Helper para converter para tons de cinza (2D), se necessário."""
        if bgr_image.ndim > 2:
            return cv2.cvtColor(bgr_image, cv2.COLOR_BGR2GRAY)
        return bgr_image

    def apply_global_threshold(self, bgr_image, threshold_value):
        """Aplica um limiar global fixo (binarização)."""
        gray = self._to_gray(bgr_image)
        _, result_img = cv2.threshold(
            gray, 
            int(threshold_value), 
            255, 
            cv2.THRESH_BINARY
        )
        # Converte de volta para BGR (3 canais)
        return cv2.cvtColor(result_img, cv2.COLOR_GRAY2BGR)

    def apply_otsu_threshold(self, bgr_image):
        """Aplica o método de Otsu para encontrar o limiar ideal."""
        gray = self._to_gray(bgr_image)
        _, result_img = cv2.threshold(
            gray, 
            0, # O valor é ignorado quando Otsu é usado
            255, 
            cv2.THRESH_BINARY + cv2.THRESH_OTSU
        )
        # Converte de volta para BGR (3 canais)
        return cv2.cvtColor(result_img, cv2.COLOR_GRAY2BGR)

    def apply_adaptive_threshold(self, bgr_image):
        """Aplica limiarização adaptativa (média)."""
        gray = self._to_gray(bgr_image)
        result_img = cv2.adaptiveThreshold(
            gray,
            255,
            cv2.ADAPTIVE_THRESH_MEAN_C,
            cv2.THRESH_BINARY,
            11,
            2
        )
        # Converte de volta para BGR (3ais)
        return cv2.cvtColor(result_img, cv2.COLOR_GRAY2BGR)

    def apply_multi_threshold(self, bgr_image, levels):
        """Aplica limiarização multissegmentada."""
        gray = self._to_gray(bgr_image)
        img_out = np.zeros_like(gray)
        
        pixel_values = np.linspace(0, 255, levels, dtype=int)
        thresholds = np.linspace(0, 256, levels + 1, dtype=int)

        for i in range(levels):
            T_low = thresholds[i]
            T_high = thresholds[i+1]
            pixel_val = pixel_values[i]
            
            mask = (gray >= T_low) & (gray < T_high)
            img_out[mask] = pixel_val
            
        img_out[gray == 255] = 255
            
        # Converte de volta para BGR (3 canais)
        return cv2.cvtColor(img_out, cv2.COLOR_GRAY2BGR)