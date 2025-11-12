# pdi_studio/models/color_model.py

import cv2
import numpy as np
from PIL import Image

class ColorModel:
    """
    Contém a lógica para todas as conversões de sistemas de cores.
    """
    def to_hsv(self, bgr_image):
        """Converte uma imagem BGR para HSV."""
        return cv2.cvtColor(bgr_image, cv2.COLOR_BGR2HSV)

    def to_lab(self, bgr_image):
        """Converte uma imagem BGR para LAB."""
        return cv2.cvtColor(bgr_image, cv2.COLOR_BGR2Lab)

    def to_cmyk(self, bgr_image):
        """
        Converte uma imagem BGR para CMYK.
        """
        # Converte de OpenCV (BGR) para o formato que a Pillow usa (RGB)
        rgb_image = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2RGB)
        pil_image = Image.fromarray(rgb_image)

        # Converte para CMYK
        cmyk_image = pil_image.convert("CMYK")

        # Para podermos exibir na tela, convertemos de volta para RGB e depois para BGR
        pil_rgb_again = cmyk_image.convert("RGB")
        numpy_rgb_again = np.array(pil_rgb_again)
        
        return cv2.cvtColor(numpy_rgb_again, cv2.COLOR_RGB2BGR)

    def to_rgba(self, bgr_image):
        """Converte uma imagem BGR para BGRA."""
        return cv2.cvtColor(bgr_image, cv2.COLOR_BGR2BGRA)