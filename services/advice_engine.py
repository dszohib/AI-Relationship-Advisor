def generate_advice(score):
    if score > 0.8:
        return "Highly compatible! Keep communication open."
    elif score > 0.5:
        return "Moderate compatibility. Focus on understanding each other."
    else:
        return "Low compatibility. Consider counseling or improving communication."