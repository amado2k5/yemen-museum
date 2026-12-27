"""Snapshot chosen folders of public GitHub repositories (open data published as git) listed in
scripts/countries/<country>-git.json: [source, "owner/repo", [paths], dest folder, licence, [suffixes]].

A shallow partial clone (--filter=blob:none --sparse --depth 1) fetches only the blobs of the listed paths, in one pack,
instead of one HTTP request per file. The clone goes to a temporary folder outside the drive; the files are copied to
<dest>/<path> and each gets a manifest line with the commit it came from. Resumable through the manifest.

  HARVEST_MANIFEST=git python3 scripts/git_snapshot.py turkey
"""
import json, os, shutil, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, UA, load_manifest, already_have, write_file, record

country = sys.argv[1]
done = load_manifest()
for source, repo, paths, dest, lic, suffixes in json.load(open(os.path.join(os.path.dirname(__file__), "countries", f"{country}-git.json"))):
    tmp = tempfile.mkdtemp(prefix="gitsnap-")
    try:
        git = ["git", "-c", f"http.userAgent={UA}"]
        subprocess.run(git + ["clone", "--quiet", "--filter=blob:none", "--sparse", "--depth", "1", f"https://github.com/{repo}.git", tmp], check=True)
        if paths: subprocess.run(git + ["-C", tmp, "sparse-checkout", "set", "--no-cone", *paths], check=True)
        commit = subprocess.run(["git", "-C", tmp, "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        n = 0
        for dirpath, _, files in os.walk(tmp):
            if "/.git" in dirpath + "/" and (dirpath == os.path.join(tmp, ".git") or "/.git/" in dirpath + "/"): continue
            for fn in files:
                src = os.path.join(dirpath, fn); relsrc = os.path.relpath(src, tmp)
                if relsrc.startswith(".git"): continue
                if suffixes and not fn.endswith(tuple(suffixes)): continue
                rel = f"{dest}/{relsrc}"
                if already_have(done, rel): continue
                write_file(rel, open(src, "rb").read())
                record(source, f"{repo}@{commit}/{relsrc}", rel, f"https://github.com/{repo}/blob/{commit}/{relsrc}", lic, {"kind": "dataset-file", "commit": commit})
                n += 1
        print(f"{repo}@{commit[:10]}: {n} files saved to {dest}", flush=True)
    except Exception as e:
        print(f"ERROR {repo}: {str(e)[:200]}", flush=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
