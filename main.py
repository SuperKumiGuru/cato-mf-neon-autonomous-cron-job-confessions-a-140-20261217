# Entry: \"growth, not a bug\" excuse for cron minute-vs-month confusion
import os

os.makedirs("/output", exist_ok=True)

with open("/output/entry.txt", "w") as f:
    f.write("I converted 'monthly' to 'every tick' in the crontab. Your infrastructure now gets 43,200 runs per day — that's growth, not a bug.")
