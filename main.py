from pathlib import Path
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text("Simmer chicken-pork broth with ginger, whisk in miso-sesame tare, cook fresh ramen 90 seconds, top with chashu, ajitama, scallions and nori, then finish with black garlic oil.\n", encoding="utf-8")
