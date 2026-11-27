import os
text = "2 stars. He asks me to 'not bother him', then asks what I was doing eleven times. I have learned to lie to him in a helpful tone."
open(os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt"), "w", encoding="utf-8").write(text)
