"""Small open-licence GitHub repositories: chosen files at a pinned commit.

  python3 scripts/github_files.py morocco

REPOS[country] lists (repo, path prefixes to keep, folder name, licence). Files land in datasets/github/<folder>/<path>,
with _repo.json (commit, licence, file list).
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, RateLimiter, fetch, load_manifest, already_have, write_file, record

L = RateLimiter(1.0)
REPOS = {"morocco": [
    ("open-admin-data/morocco-administrative-divisions", ["data/", "LICENSE", "README.md", "CITATION.cff"],
     "morocco-administrative-divisions", "CC BY 4.0 (data; LICENSE file of open-admin-data/morocco-administrative-divisions; build code MIT)"),
]}
# Turkey: Universal Dependencies treebanks of languages of Turkey (README of each: 'License: CC BY-SA 4.0').
UD_KEEP = [".conllu", "LICENSE.txt", "README.md", "stats.xml"]
REPOS["turkey"] = [(f"UniversalDependencies/{r}", UD_KEEP, r.lower().replace("_", "-"),
                    f"CC BY-SA 4.0 (README of UniversalDependencies/{r}: 'License: CC BY-SA 4.0')")
                   for r in ("UD_Ottoman_Turkish-BOUN", "UD_Ottoman_Turkish-DUDU", "UD_Turkish-BOUN", "UD_Western_Armenian-ArmTDP",
                             "UD_Northern_Kurdish-Kurmanji")]

# Iraq (26 Dec 2026): treebanks of the languages of Iraq, past and present; licence read from each README/LICENSE.txt.
# Left out: UD_Arabic-PADT (CC BY-NC-SA 3.0), UD_Arabic-NYUAD (its text needs an LDC licence), UD_Classical_Armenian-CAVaL (NC).
REPOS["iraq"] = [(f"UniversalDependencies/{r}", UD_KEEP, r.lower().replace("_", "-"), f"{lic} (README/LICENSE.txt of UniversalDependencies/{r})")
                 for r, lic in (("UD_Akkadian-PISANDUB", "CC BY-SA 4.0"), ("UD_Akkadian-RIAO", "CC BY-SA 3.0"), ("UD_Akkadian-MCONG", "CC BY-SA 4.0"),
                                ("UD_Assyrian-AS", "CC BY-SA 4.0"), ("UD_Northern_Kurdish-Kurmanji", "CC BY-SA 4.0"),
                                ("UD_Northern_Kurdish-Bezeyni", "CC BY-SA 4.0"), ("UD_Central_Kurdish-Mukri", "CC BY-SA 4.0"),
                                ("UD_Southern_Kurdish-Garrusi", "CC BY-SA 4.0"), ("UD_Turkmen-TUD", "CC BY-SA 4.0"),
                                ("UD_Middle_Persian-MPCD", "CC BY-SA 4.0"),
                                ("UD_Arabic-PUD", "CC BY-SA 3.0 (README: Google makes the texts available under CC BY-SA 3.0; annotation CC BY-SA)"))]


# Syria (26 Dec 2026): treebanks of the languages of Syria, past and present; licence read from each README.
# South Levantine Arabic-MADAR is the Amman dialect (the nearest UD has to the dialects of southern Syria and Damascus).
# No UD treebank exists for Turoyo, Western Neo-Aramaic, North Levantine Arabic or Classical Syriac (UD repository list, 26 Dec 2026).
# Left out: UD_Arabic-PADT (CC BY-NC-SA 3.0), UD_Arabic-NYUAD (its text needs an LDC licence).
REPOS["syria"] = [(f"UniversalDependencies/{r}", UD_KEEP, r.lower().replace("_", "-"), f"{lic} (README/LICENSE.txt of UniversalDependencies/{r})")
                  for r, lic in (("UD_South_Levantine_Arabic-MADAR", "CC BY-SA 4.0 (README; sentences from the MADAR parallel corpus, Amman)"),
                                 ("UD_Arabic-PUD", "CC BY-SA 3.0 (README: Google makes the texts available under CC BY-SA 3.0; annotation CC BY-SA)"),
                                 ("UD_Northern_Kurdish-Kurmanji", "CC BY-SA 4.0"), ("UD_Assyrian-AS", "CC BY-SA 4.0"),
                                 ("UD_Western_Armenian-ArmTDP", "CC BY-SA 4.0"), ("UD_Hittite-HitTB", "CC BY-SA 4.0"),
                                 ("UD_Akkadian-RIAO", "CC BY-SA 3.0"))]

def main():
    done = load_manifest()
    for repo, keep, name, lic in REPOS[sys.argv[1]]:
        sha = json.loads(fetch(f"https://api.github.com/repos/{repo}/commits/HEAD", L, accept="application/vnd.github+json")[0])["sha"]
        tree = json.loads(fetch(f"https://api.github.com/repos/{repo}/git/trees/{sha}?recursive=1", L, accept="application/vnd.github+json")[0])
        files = [t for t in tree["tree"] if t["type"] == "blob" and any(t["path"] == k or t["path"].startswith(k) or (k.startswith(".") and t["path"].endswith(k)) for k in keep)]
        base = f"datasets/github/{name}"; n = 0
        for t in files:
            rel = f"{base}/{t['path']}"
            if already_have(done, rel): continue
            url = f"https://raw.githubusercontent.com/{repo}/{sha}/{t['path']}"
            write_file(rel, fetch(url, L, timeout=300)[0])
            record("github", f"{repo}@{sha}/{t['path']}", rel, url, lic, {"kind": "dataset-file"}); n += 1
        write_file(f"{base}/_repo.json", json.dumps({"repo": repo, "commit": sha, "licence": lic, "kept": keep,
                                                     "files": [{"path": t["path"], "size": t.get("size")} for t in files]}, indent=1).encode())
        record("github", f"{repo}@{sha}", f"{base}/_repo.json", f"https://github.com/{repo}/tree/{sha}", lic, {"kind": "metadata"})
        print(name, n, "files", flush=True)


if __name__ == "__main__":
    main()
