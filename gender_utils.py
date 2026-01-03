def detect_gender(name: str) -> str:
    name = name.lower()

    if name.endswith("а") or name.endswith("я"):
        return "female"
    return "male"