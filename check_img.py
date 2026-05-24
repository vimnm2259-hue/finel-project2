from PIL import Image
import sys

def analyze(path):
    try:
        img = Image.open(path)
        img = img.convert('RGB')
        img.thumbnail((50, 50))
        colors = img.getcolors(2500)
        colors.sort(key=lambda x: x[0], reverse=True)
        top_colors = [c[1] for c in colors[:5]]
        print(f"{path}: size={img.size}, top colors={top_colors}")
    except Exception as e:
        print(f"Error on {path}: {e}")

analyze("images/hero_bg.jpg")
analyze("images/bg.png")
analyze("images/bg2.png")
