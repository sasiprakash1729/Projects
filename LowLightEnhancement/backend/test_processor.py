from PIL import Image
from prompt_analyzer import analyze_prompt
from image_processor import process_image


# Load image
image = Image.open("test.jpg").convert("RGB")


# User prompt
prompt = "Make this brighter, remove noise and make it sharper."


# Understand prompt
plan = analyze_prompt(prompt)

print("EDIT PLAN:")
print(plan)


# Apply edits
result = process_image(image, plan)


# Save result
result.save("result.jpg")

print("Done! Saved as result.jpg")
