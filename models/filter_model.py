# pdi_studio/models/filter_model.py

import cv2
import numpy as np

class FilterModel:
    """
    Contém a lógica para filtros de detecção de borda.
    """

    def _to_gray(self, bgr_image):
        """Helper para converter para tons de cinza (2D), se necessário."""
        if bgr_image.ndim > 2:
            return cv2.cvtColor(bgr_image, cv2.COLOR_BGR2GRAY)
        return bgr_image

    def apply_sobel(self, bgr_image):
        """Aplica o filtro Sobel [cite: 1213-1216]."""
        gray = self._to_gray(bgr_image)
        # Calcula os gradientes X e Y
        sobel_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3) 
        sobel_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3) 
        # Calcula a magnitude
        magnitude = cv2.magnitude(sobel_x, sobel_y)
        # Converte de volta para 8-bit
        sobel_img = cv2.convertScaleAbs(magnitude)
        # Converte para BGR para consistência
        return cv2.cvtColor(sobel_img, cv2.COLOR_GRAY2BGR)

    def apply_prewitt(self, bgr_image):
        """Aplica o filtro Prewitt [cite: 1254-1257]."""
        gray = self._to_gray(bgr_image)
        # Kernels Prewitt
        kernel_x = np.array([[1, 0, -1], [1, 0, -1], [1, 0, -1]], dtype=np.float32) 
        kernel_y = np.array([[1, 1, 1], [0, 0, 0], [-1, -1, -1]], dtype=np.float32) 
        # Aplica os filtros
        prewitt_x = cv2.filter2D(gray, -1, kernel_x) 
        prewitt_y = cv2.filter2D(gray, -1, kernel_y) 
        # Calcula a magnitude
        magnitude = cv2.magnitude(prewitt_x.astype(float), prewitt_y.astype(float)) 
        prewitt_img = cv2.convertScaleAbs(magnitude)
        return cv2.cvtColor(prewitt_img, cv2.COLOR_GRAY2BGR)

    def apply_laplace(self, bgr_image):
        """Aplica o filtro Laplaciano [cite: 1310-1314]."""
        gray = self._to_gray(bgr_image)
        # Aplica o filtro
        laplace = cv2.Laplacian(gray, cv2.CV_64F, ksize=3)
        # Converte para 8-bit
        laplace_img = cv2.convertScaleAbs(laplace) 
        return cv2.cvtColor(laplace_img, cv2.COLOR_GRAY2BGR)

    def apply_canny(self, bgr_image):
        """Aplica o detector de bordas Canny."""
        gray = self._to_gray(bgr_image)
        # Aplica o filtro Canny com limiares (thresholds) padrão
        canny_img = cv2.Canny(gray, 100, 200)
        return cv2.cvtColor(canny_img, cv2.COLOR_GRAY2BGR)