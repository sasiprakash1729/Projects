from PIL import Image, ImageEnhance, ImageFilter
import cv2
import numpy as np


def process_image(image, plan):

    # --------------------------------
    # 1. Brightness
    # --------------------------------
    if plan["brightness"] != 1.0:
        enhancer = ImageEnhance.Brightness(image)
        image = enhancer.enhance(plan["brightness"])


    # --------------------------------
    # 2. Contrast
    # --------------------------------
    if plan["contrast"] != 1.0:
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(plan["contrast"])


    # --------------------------------
    # 3. Saturation
    # --------------------------------
    if plan["saturation"] != 1.0:
        enhancer = ImageEnhance.Color(image)
        image = enhancer.enhance(plan["saturation"])


    # --------------------------------
    # 4. Denoising
    # --------------------------------
    if plan["denoise"]:

        img_array = np.array(image)

        # OpenCV expects RGB/BGR array
        img_array = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)

        # Non-local means denoising
        img_array = cv2.fastNlMeansDenoisingColored(
            img_array,
            None,
            10,
            10,
            7,
            21
        )

        img_array = cv2.cvtColor(img_array, cv2.COLOR_BGR2RGB)

        image = Image.fromarray(img_array)


    # --------------------------------
    # 5. Sharpening
    # --------------------------------
    if plan["sharpen"]:
        image = image.filter(ImageFilter.SHARPEN)


    return image

