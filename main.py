# One Line Only: The Late-for-Work Excuse Contest
line = "My alarm went off, my cat sat on it, and by the time I negotiated his release, the bus had filed a restraining order."
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
# End of entry — late-for-work excuse in /output/entry.txt, 120 chars or fewer
