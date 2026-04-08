import yaml

def load_prompts():
    with open("config/prompt.yaml", "r") as f:
        return yaml.safe_load(f)