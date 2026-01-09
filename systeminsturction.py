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
            "career_runs": {"type": "number"},
            "career_century": {"type": "number"},
            "major_trophies": {"type": "number"},
            "career_wicket": {"type": "number"}
        },
        "required": ["name"]
    }
}

prompt = """
List the top cricket players of all time.
Return ONLY valid JSON matching the schema.
Use approximate statistics.
Include at least 3 players.
"""


system='you are crtic who focus on selection best from the promt'



r = ollama.generate(
    model="llama3",
    prompt=prompt,
    format=FORMAT,
    system=system
)

print(r["response"])
