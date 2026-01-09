import ollama
import json

FORMAT = {
    "type": "array",
    "items": {
        "type": "object",
        "properties": {
            "name": {"type": "string"},
            "position": {"type": "string"},
            "clubs": {"type": "array", "items": {"type": "string"}},
            "national_team": {"type": "string"},
            "career_goals": {"type": "number"},
            "career_assists": {"type": "number"},
            "major_trophies": {"type": "number"},
            "ballon_dor": {"type": "number"},
            "world_cups": {"type": "number"}
        },
        "required": ["name"]
    }
}

prompt = """
List the top football players of all time.
Return ONLY valid JSON matching the schema.
Use approximate statistics.
Include at least 3 players.
"""

r = ollama.generate(
    model="llama3",
    prompt=prompt,
    format=FORMAT
)

print(r["response"])
