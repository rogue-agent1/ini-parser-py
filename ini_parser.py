class INIParser:
    def __init__(s): s.sections = {}
    def parse(s, text):
        section = "DEFAULT"
        for line in text.split("\n"):
            line = line.strip()
            if not line or line.startswith(("#", ";")): continue
            if line.startswith("[") and line.endswith("]"):
                section = line[1:-1]; s.sections.setdefault(section, {})
            elif "=" in line:
                key, val = line.split("=", 1)
                s.sections.setdefault(section, {})[key.strip()] = val.strip()
        return s.sections
    def get(s, section, key, default=None):
        return s.sections.get(section, {}).get(key, default)
    def set(s, section, key, value):
        s.sections.setdefault(section, {})[key] = str(value)
    def dump(s):
        lines = []
        for sec, vals in s.sections.items():
            lines.append(f"[{sec}]")
            for k, v in vals.items(): lines.append(f"{k} = {v}")
            lines.append("")
        return "\n".join(lines)
def demo():
    text = """[server]
host = localhost
port = 8080

[database]
name = mydb
user = admin
password = secret123
"""
    p = INIParser(); p.parse(text)
    print(f"Host: {p.get('server', 'host')}")
    print(f"DB: {p.get('database', 'name')}")
    p.set("server", "port", 9090)
    print("Updated config:"); print(p.dump())
if __name__ == "__main__": demo()
