import logging
import os
import cv2
import numpy as np
import pytesseract
from pdf2image import convert_from_path
from PIL import Image

logger = logging.getLogger(__name__)

class OCREngine:
    """Handles converting PDFs to images, preprocessing them, and running OCR."""

    def __init__(self):
        # Configure Tesseract and Poppler paths from environment variables
        self.tesseract_path = os.getenv("TESSERACT_PATH", "")
        self.poppler_path = os.getenv("POPPLER_PATH", "")

        if self.tesseract_path and os.path.exists(self.tesseract_path):
            pytesseract.pytesseract.tesseract_cmd = self.tesseract_path
            logger.debug(f"Using Tesseract at configured path: {self.tesseract_path}")

    def convert_pdf_to_images(self, pdf_path: str, dpi: int = 300) -> list[Image.Image]:
        """Converts a multi-page PDF into a list of PIL Images."""
        logger.info(f"Converting PDF to images: {pdf_path}")
        try:
            # If poppler_path is explicitly provided, use it. Otherwise rely on system PATH.
            kwargs = {"dpi": dpi}
            if self.poppler_path and os.path.exists(self.poppler_path):
                kwargs["poppler_path"] = self.poppler_path
                
            images = convert_from_path(pdf_path, **kwargs)
            logger.debug(f"Converted {len(images)} pages to images.")
            return images
        except Exception as e:
            logger.error(f"Failed to convert PDF to images: {e}")
            raise e

    def preprocess_image(self, image: Image.Image) -> Image.Image:
        """
        Preprocesses a PIL Image for better OCR results using OpenCV.
        Applies grayscale and thresholding to clean up the background.
        """
        logger.debug("Preprocessing image for OCR.")
        try:
            # Convert PIL image to OpenCV format (numpy array)
            # convert RGB to BGR for OpenCV
            open_cv_image = np.array(image)
            open_cv_image = open_cv_image[:, :, ::-1].copy()

            # 1. Convert to grayscale
            gray = cv2.cvtColor(open_cv_image, cv2.COLOR_BGR2GRAY)

            # 2. Apply Otsu's thresholding to binarize the image
            # This makes text black and background purely white, removing noise
            _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

            # Convert back to PIL Image
            processed_image = Image.fromarray(binary)
            return processed_image
            
        except Exception as e:
            logger.error(f"Image preprocessing failed, falling back to original: {e}")
            return image

    def extract_text_from_images(self, images: list[Image.Image]) -> str:
        """Extracts and merges text from a list of PIL Images using PyTesseract."""
        full_text = []
        
        for i, img in enumerate(images):
            logger.info(f"Running OCR on page {i + 1}/{len(images)}")
            try:
                processed_img = self.preprocess_image(img)
                
                # Custom config: --psm 3 assumes fully automatic page segmentation
                # It's better for invoices with distinct scattered blocks and tables
                text = pytesseract.image_to_string(processed_img, config='--psm 3')
                
                # Clean up empty lines
                clean_text = "\n".join([line.strip() for line in text.split("\n") if line.strip()])
                full_text.append(clean_text)
                
            except Exception as e:
                logger.error(f"OCR failed on page {i + 1}: {e}")
                # Continue processing other pages even if one fails
                continue
                
        return "\n\n".join(full_text)

    def process_document(self, pdf_path: str) -> str:
        """Main orchestrated method: PDF -> Images -> Preprocess -> OCR Text."""
        logger.info("Starting OCR pipeline.")
        images = self.convert_pdf_to_images(pdf_path)
        extracted_text = self.extract_text_from_images(images)
        logger.info("Completed OCR pipeline.")
        return extracted_text
