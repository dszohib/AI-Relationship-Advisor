import pandas as pd
import random
import os

os.makedirs("data", exist_ok=True)

# Sample personality traits and conversation patterns
personalities = ["Introvert", "Extrovert", "Ambivert"]
conversation_styles = ["Supportive", "Argumentative", "Neutral"]

data = []
for _ in range(2000):  # large dataset
    p1 = random.choice(personalities)
    p2 = random.choice(personalities)
    conv = random.choice(conversation_styles)
    # Compatibility score 0-1 (random for demo)
    score = round(random.uniform(0.2, 1.0), 2)
    data.append([p1, p2, conv, score])

df = pd.DataFrame(data, columns=["person1_type","person2_type","conversation_style","compatibility_score"])
df.to_csv("data/couples_dataset.csv", index=False)
print("Dataset generated at data/couples_dataset.csv")