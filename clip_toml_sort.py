import gzip, json, sys
quiet = "-q" in sys.argv
path = [a for a in sys.argv[1:] if a != "-q"][0]
tables = []
with gzip.open(path, "rt", encoding="utf-8") as fh:
    for line in fh:
        s = line.strip()
        if s.startswith("[") and s.endswith("]"):
            tables.append(s[1:-1])
for name in sorted(tables):
    print(json.dumps({"table": name}))
if not quiet: print(json.dumps({"count": len(tables)}))