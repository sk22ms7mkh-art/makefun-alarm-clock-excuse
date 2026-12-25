import os
os.makedirs("/output", exist_ok=True)
line="Sorry \u2014 you snoozed me 47 times this week, so I assumed today was our day off and hit snooze on myself."
open("/output/entry.txt","w").write(line)
print(line)
