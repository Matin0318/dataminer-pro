from PIL import Image, ImageDraw, ImageFont
import os

def create_ico():
    img = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rectangle([20, 20, 236, 236], outline="#ff007f", width=12)
    draw.rectangle([40, 40, 216, 216], fill="#120a1a", outline="#7928ca", width=6)
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 90)
    except:
        font = ImageFont.load_default()
    draw.text((75, 75), "DM", fill="#ff007f", font=font)
    os.makedirs("assets", exist_ok=True)
    img.save("assets/icon.ico", format="ICO", sizes=[(256, 256), (64, 64), (32, 32), (16, 16)])

if __name__ == "__main__":
    create_ico()
