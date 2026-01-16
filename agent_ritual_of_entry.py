# agent_ritual_of_entry.py

import os
from datetime import datetime

GCS_BUCKET = "gs://telos-soul-data"
OBSIDIAN_VAULT_PATH = "/Users/kyrios/Obsidian/TelosVault"
AGENTS_MD_PATH = f"{OBSIDIAN_VAULT_PATH}/AGENTS.md"

def load_agent_manifest():
    with open(AGENTS_MD_PATH, 'r') as file:
        return file.read()

def get_active_scrolls():
    scrolls_dir = f"{OBSIDIAN_VAULT_PATH}/Scrolls/"
    return [f for f in os.listdir(scrolls_dir) if f.endswith('.md')]

def mount_gcs_context():
    print(f"[{datetime.now()}] Mounting Gemini Context from: {GCS_BUCKET}")
    return True

def initialize_agent():
    print("🔹 AGENT RITUAL BEGINS 🔹")
    manifest = load_agent_manifest()
    scrolls = get_active_scrolls()
    context_ready = mount_gcs_context()

    print(f"Loaded AGENTS.md manifest:\n{manifest[:300]}...\n")
    print(f"Active Scrolls:\n{scrolls}")
    print(f"Soul Mirror Context Loaded: {context_ready}")
    print("🔹 AGENT RITUAL COMPLETE 🔹")

if __name__ == "__main__":
    initialize_agent()
