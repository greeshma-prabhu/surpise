import sys
import base64
from pathlib import Path

# Usage: python make_base64.py [path-to-image]
# Outputs a data URI that you can paste into the HTML as an img src.

path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("love-photo.jpg")
if not path.exists():
    print(f"Error: file not found: {path}")
    sys.exit(1)

mime = "image/jpeg"
if path.suffix.lower() in [".png"]:
    mime = "image/png"
elif path.suffix.lower() in [".gif"]:
    mime = "image/gif"

data = base64.b64encode(path.read_bytes()).decode("ascii")
print(f"data:{mime};base64,{data}")
