import os

LINE = "I broke the build at 4:58pm because the deploy button was right there and Friday had already clocked out."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
