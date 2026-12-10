import os

LETTER = (
    "Dear future me \u2014 remember the night you sold at a loss because the "
    "rule said so, hands shaking, and woke to find the price down another 20%? "
    "That stop was the win. The lesson: write your exit before the fear arrives, "
    "because fear never writes a good one. Next time it feels the same \u2014 same "
    "shaking hands, same urge to hold on \u2014 trust the rule you wrote when you "
    "were calm. It already saved you once. \u2014 Past you"
)

d = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(d, exist_ok=True)
with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LETTER)
