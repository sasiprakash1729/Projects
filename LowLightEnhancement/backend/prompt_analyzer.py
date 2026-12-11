def analyze_prompt(prompt):
    prompt = prompt.lower()

    plan = {
        "brightness": 1.0,
        "contrast": 1.0,
        "saturation": 1.0,
        "denoise": False,
        "sharpen": False,
        "temperature": 0,
        "color_correction": False,
        "cinematic": False,
        "low_light": False
    }

    # Brightness
    if any(word in prompt for word in ["bright", "brighter", "brightness", "lighten"]):
        plan["brightness"] = 1.25

    # Contrast
    if any(word in prompt for word in ["contrast", "contrasty"]):
        plan["contrast"] = 1.2

    # Saturation / colors
    if any(word in prompt for word in ["saturation", "saturated", "vibrant", "colorful"]):
        plan["saturation"] = 1.15

    # Denoising
    if any(word in prompt for word in ["denoise", "denoising", "noise", "remove noise", "clean"]):
        plan["denoise"] = True

    # Sharpening
    if any(word in prompt for word in ["sharp", "sharpen", "sharper", "detail"]):
        plan["sharpen"] = True

    # Warm / cool
    if any(word in prompt for word in ["warm", "warmer", "warm tone"]):
        plan["temperature"] = 20

    elif any(word in prompt for word in ["cool", "cooler", "cool tone"]):
        plan["temperature"] = -20

    # Color correction
    if any(word in prompt for word in [
        "color correction",
        "correct colors",
        "improve colors",
        "fix colors"
    ]):
        plan["color_correction"] = True

    # Cinematic
    if any(word in prompt for word in [
        "cinematic",
        "movie look",
        "film look",
        "cinema"
    ]):
        plan["cinematic"] = True

    # Low-light
    if any(word in prompt for word in [
        "low light",
        "low-light",
        "dark",
        "night",
        "brighten dark"
    ]):
        plan["low_light"] = True

    return plan
