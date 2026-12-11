from flask import Flask, request, send_file
from flask_cors import CORS
from PIL import Image
import torch
import numpy as np
from io import BytesIO
from model import enhance_net_nopool
from prompt_analyzer import analyze_prompt
from image_processor import process_image

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model = enhance_net_nopool().to(device)
model.load_state_dict(torch.load('Epoch99.pth', map_location=device))
model.eval()

@app.route("/")
def home():
    return "Low-Light Backend Running!"

@app.route("/enhance", methods=["POST"]) 
def enhance():
    file = request.files.get('image')
    if not file:
        return "No file uploaded", 400

    img = Image.open(file).convert('RGB')
    orig_size = img.size

    img_resized = img.resize((256, 256))
    tensor = torch.from_numpy(np.array(img_resized) / 255.0).float()
    tensor = tensor.permute(2, 0, 1).unsqueeze(0).to(device)

    with torch.no_grad():
        _, enhanced_tensor, _ = model(tensor)

    # ✅ No (tensor+1)/2 anymore
    enhanced_np = enhanced_tensor.squeeze(0).permute(1, 2, 0).cpu().numpy()
    enhanced_np = np.clip(enhanced_np, 0, 1)

    # ✅ Optional: slight gamma fix to reduce over-bright
    enhanced_np = enhanced_np ** 0.8

    enhanced_np = (enhanced_np * 255).astype(np.uint8)
    enhanced_img = Image.fromarray(enhanced_np)

    enhanced_img = enhanced_img.resize(orig_size, Image.BICUBIC)

    buf = BytesIO()
    enhanced_img.save(buf, format='JPEG')
    buf.seek(0)

    return send_file(buf, mimetype="image/jpeg")


@app.route("/edit", methods=["POST"])
def edit():

    # Get image
    file = request.files.get("image")

    # Get prompt
    prompt = request.form.get("prompt", "")

    if not file:
        return "No image uploaded", 400

    if not prompt:
        return "No prompt provided", 400

    # --------------------------------
    # 1. Understand prompt
    # --------------------------------
    plan = analyze_prompt(prompt)

    print("PROMPT:", prompt)
    print("EDIT PLAN:", plan)

    # --------------------------------
    # 2. Load image
    # --------------------------------
    image = Image.open(file).convert("RGB")

    # --------------------------------
    # 3. Apply edits
    # --------------------------------
    result = process_image(image, plan)

    # --------------------------------
    # 4. Return image
    # --------------------------------
    buffer = BytesIO()

    result.save(buffer, format="JPEG", quality=95)

    buffer.seek(0)

    return send_file(
        buffer,
        mimetype="image/jpeg"
    )



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
