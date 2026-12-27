import re, glob, collections

cur = 'جنيه|ريال|درهم|دينار|EGP'
pat = re.compile(r'([٠-٩0-9][٠-٩0-9.,٫]*)\s*(?:%s)' % cur)
ok = {'٧٥', '٢٥٠', '٥٠٠', '٧٥٠', '٥٠', '١٠٠', '١٥٠', '٣١٫٢٥', '٤٩٩', '٢٩٩', '٢٠٠٠', '٣٠٠٠', '٤٠٠٠', '٤٠٠', '٢٠', '١٣٠', '٦٥', '٢', '١٣', '٧'}
found = collections.defaultdict(collections.Counter)
for p in glob.glob('**/*.html', recursive=True):
    if p.startswith('files/'):
        continue
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'<script.*?</script>', '', s, flags=re.S)
    s = re.sub(r'<style.*?</style>', '', s, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', s)
    for m in pat.finditer(t):
        found[m.group(1)][p] += 1
print('distinct values:', len(found))
for v, pages in sorted(found.items(), key=lambda x: -sum(x[1].values())):
    mark = '' if v in ok else '  <== NOT IN LIST'
    print(f'{v:>8} x{sum(pages.values()):<4} in {len(pages):<3} pages  e.g. {sorted(pages)[0]}{mark}')
