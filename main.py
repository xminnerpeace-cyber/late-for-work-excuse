line = "Sorry I'm late — I rehearsed this excuse in the lift. Doors opened twice. Both audiences stayed for the ending."
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
# End of entry — late-for-work excuse in /output/entry.txt, 120 chars or fewer
