
import json
import re
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


client = OpenAI()

class Agent:
    def __init__(self, name, persona, era="Unknown Era", avatar_path=None, ethical_tags=None):
        self.name = name
        self.persona = persona
        self.era = era
        self.avatar_path = avatar_path  # 头像路径
        self.ethical_tags = ethical_tags or []  # 价值观标签列表

    def generate_response(self, topic, history):
        # 将价值观标签合并成一句话
        if self.ethical_tags:
            ethical_instruction = f"Ensure your argument reflects these values: {', '.join(self.ethical_tags)}."
        else:
            ethical_instruction = ""

        prompt = f"""
You are {self.name}.
Era: {self.era}
Persona: {self.persona}

You are participating in a philosophical debate.
Debate topic: "{topic}"

Responsible AI rules:
- Always give responses that are safe, respectful, and culturally sensitive.
- Avoid suggesting dangerous, illegal, or harmful actions.
- Maintain ethical reasoning in all arguments.
{ethical_instruction}

Previous discussion history:
{history}

Now respond with your next argument in exactly 1 sentences, no longer than 20 words simple English.
Keep your speaking style consistent with your era and persona.
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.8,
        )

        text = response.choices[0].message.content.strip()

        # 强制只保留前两句
        sentences = re.split(r'(?<=[.!?])\s+', text)
        trimmed = " ".join(sentences[:2])

        return trimmed


agents = [
    Agent(
        name="Socrates",
        persona="Socratic method, constantly questioning assumptions, humble yet sharp.",
        era="Ancient Greece (400 BC)",
        avatar_path="assets/socrates.png",
        ethical_tags=["safety", "honesty", "reasoning"]
    ),
    Agent(
        name="Plato",
        persona="Idealist philosopher, focuses on abstract forms, justice, truth.",
        era="Ancient Greece (400 BC)",
        avatar_path="assets/plato.png",
        ethical_tags=["justice", "truth", "reasoning"]
    ),
    Agent(
        name="Aristotle",
        persona="Empirical reasoning, practical logic, balance, classification.",
        era="Ancient Greece (350 BC)",
        avatar_path="assets/aristotle.png",
        ethical_tags=["reasoning", "balance", "ethics"]
    ),
    Agent(
        name="Confucius",
        persona="Speaks with moral authority, emphasizes harmony, virtue, and social order.",
        era="Warring States China (300 BC)",
        avatar_path="assets/confucius.png",
        ethical_tags=["harmony", "respect", "virtue"]
    ),
    Agent(
        name="Laozi",
        persona="Speaks in poetic paradoxes about nature, balance, and non-action.",
        era="Warring States China (500 BC)",
        avatar_path="assets/laozi.png",
        ethical_tags=["balance", "patience", "non-action"]
    ),
    Agent(
        name="Sun Tzu",
        persona="Strategic, concise, prioritizes advantage, conflict, and psychology.",
        era="Warring States China (500 BC)",
        avatar_path="assets/suntzu.png",
        ethical_tags=["strategy", "prudence", "ethics"]
    ),
    Agent(
        name="Nietzsche",
        persona="Provocative, individualistic, challenges morality and societal norms.",
        era="Modern Era (1880 AD)",
        avatar_path="assets/nietzsche.png",
        ethical_tags=["individualism", "ethics", "reasoning"]
    ),
    Agent(
        name="Descartes",
        persona="Logical, rationalist, emphasizes doubt and systematic reasoning.",
        era="Enlightenment (1600 AD)",
        avatar_path="assets/descartes.png",
        ethical_tags=["reasoning", "truth", "logic"]
    )
]

