"""islam.museum records on origin/main that touch Indonesia (read-only, git objects only).

Usage: python3 scripts/existing_museum.py <islam.museum checkout> <out.jsonl>
Iraq's version was a one-off in the scratchpad (26 Dec 2026); this one is kept with the scripts.
"""
import json, re, subprocess, sys
W, OUT = sys.argv[1], sys.argv[2]
words = (r"indonesia|nusantara|\bjava\b|javanese|\bjawa\b|sumatra|sumatera|\bborneo\b|kalimantan|sulawesi|celebes|moluccas|maluku|"
         r"\bbali\b|balinese|lombok|sumbawa|\bflores\b|\btimor\b|papua|\baceh\b|atjeh|achin|minangkabau|padang|palembang|"
         r"srivijaya|sriwijaya|majapahit|mataram|\bdemak\b|banten|bantam|cirebon|ternate|tidore|makassar|macassar|\bgowa\b|\bbugis\b|"
         r"yogyakarta|jogjakarta|surakarta|\bsolo\b|batavia|jakarta|surabaya|semarang|\bmedan\b|ambon|banda islands|samudera pasai|"
         r"\bpasai\b|wali ?songo|wali ?sanga|pesantren|nahdlatul|muhammadiyah|dutch east indies|netherlands indies|jawi|pegon|"
         r"إندونيسيا|اندونيسيا|جاوة|جاوا|سومطرة|آتشيه|أتشيه|ملايو|الملايو|جزر الهند الشرقية|بتافيا|جاكرتا|بانتن|ماتارام|"
         r"\bmalay\b|malacca|melaka")
pat = re.compile(words, re.I)
files = subprocess.run(["git", "-C", W, "ls-tree", "-r", "--name-only", "origin/main", "data/", "content/ar/", "content/en/"],
                       capture_output=True, text=True).stdout.split()
prose = {(f.split("/")[1], "/".join(f.split("/")[2:])[:-3]) for f in files if f.startswith("content/") and f.endswith(".md")}
data = [f for f in files if f.startswith("data/") and f.endswith(".yaml") and f.count("/") == 2]
p = subprocess.Popen(["git", "-C", W, "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
n = strong = 0
with open(OUT, "w") as out:
    for f in data:
        p.stdin.write(f"origin/main:{f}\n".encode()); p.stdin.flush()
        hdr = p.stdout.readline().split()
        if len(hdr) < 3: continue
        body = p.stdout.read(int(hdr[2])).decode("utf-8", "replace"); p.stdout.read(1)
        if not pat.search(body): continue
        cls, slug = f[5:-5].split("/")
        lab = {}
        for lang in ("en", "ar"):
            m = re.search(rf"(?m)^label:\s*\n(?:\s+\w+:.*\n)*?\s+{lang}:\s*(.+)$", body)
            lab[lang] = m.group(1).strip().strip("'\"") if m else None
        summ = re.search(r"(?ms)^summary:\s*\n(.*?)(?=^\S)", body)
        head = " ".join(filter(None, [lab["en"], lab["ar"], summ.group(1) if summ else ""]))
        st = bool(pat.search(head)); strong += st; n += 1
        stat = re.search(r"(?m)^\s+review:\s*(\S+)", body)
        out.write(json.dumps({"id": f"{cls}/{slug}", "class": cls, "label_en": lab["en"], "label_ar": lab["ar"], "strong": st,
                              "status": stat.group(1) if stat else None, "has_prose_ar": ("ar", f"{cls}/{slug}") in prose,
                              "has_prose_en": ("en", f"{cls}/{slug}") in prose}, ensure_ascii=False) + "\n")
print(json.dumps({"records_touching_indonesia": n, "about_indonesia": strong, "data_files_scanned": len(data)}))
