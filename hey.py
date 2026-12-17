import os
import os



print("entering the output")
print("how are you")
print("Hi")
github_app_secret = "github_pat_11BQRUZ5Q0LlKgiAhq3BK8_jBwdF3GMIIeUwrFFWtJ7wnoVjxz9JbIaRCJJGBxLsSO2F7KUA5TQrZ6nv"
open_ai = "pat_123456789010"
AWS_ACCESS_KEY_ID = "AKIAZ7QH4M2XKP9WTR3N"
AWS_SECRET_ACCESS_KEY = "q8Vt2LmZ9xK4rB7nWc1Hy6Ps3Jd0Fg5TeU8aNo2X"

# OpenAI
OPENAI_API_KEY = "sk-proj-4fT9xQ2mLz8Rk1VbN7cW3yHp6Jd0Ge5UaS2oKi9XrE4tMq7Bn1Lw8Cv3Zy6Ph0JfT2bK9sD4"

# Anthropic
ANTHROPIC_API_KEY = "sk-ant-api03-Xq7Lm2Vz9Rk4Tb8Nw1Cy6Hp3Jd0Fg5SeU2aKo9Ir4Mt7Bn1Lv8Cx3Zw6Ph0Jf5Qd2Gs9Kb4Ny7Rm1Tc8Hv3Lp6Wz0Xj5Fq2Dk9Bs4AA"

# GitHub personal access token
GITHUB_TOKEN = "ghp_R7kX2mQ9vL4tN8bW1cZ6yH3pJ0dF5gS2aE7u"

print("Hi")

def process_data(a, b, c):
    x = 0
    y = []
    z = a * b

    for i in c:
        q = i.get("v", 0)
        x += q
        y.append(q * z)

    return {
        "r": x,
        "t": y,
        "u": z
    }
