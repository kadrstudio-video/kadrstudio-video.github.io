import subprocess, os, re

M = [
 ('files/samples/cairorec-15s-cut.mp4', 'files/samples/sample-01.mp4'),
 ('files/samples/capitaldental-15s.mp4', 'files/samples/sample-02.mp4'),
 ('files/samples/charco-sample.mp4', 'files/samples/sample-03.mp4'),
 ('files/samples/climax-15s-cut.mp4', 'files/samples/sample-04.mp4'),
 ('files/samples/contentkhana-15s.mp4', 'files/samples/sample-05.mp4'),
 ('files/samples/cosmodental-15s.mp4', 'files/samples/sample-06.mp4'),
 ('files/samples/drkhaleddental-15s.mp4', 'files/samples/sample-07.mp4'),
 ('files/samples/drmohamedemad-15s-4pairs.mp4', 'files/samples/sample-08.mp4'),
 ('files/samples/drmohamedemad-15s.mp4', 'files/samples/sample-09.mp4'),
 ('files/samples/eph-showreel-recut.mp4', 'files/samples/sample-10.mp4'),
 ('files/samples/kazlak-sample.mp4', 'files/samples/sample-11.mp4'),
 ('files/samples/krijo-showreel-recut.mp4', 'files/samples/sample-12.mp4'),
 ('files/samples/mediaandmore-15s.mp4', 'files/samples/sample-13.mp4'),
 ('files/samples/myntmore-style-a-fast.mp4', 'files/samples/sample-14.mp4'),
 ('files/samples/myntmore-style-b-clean.mp4', 'files/samples/sample-15.mp4'),
 ('files/samples/premiadental-15s.mp4', 'files/samples/sample-16.mp4'),
 ('files/samples/sami-clinics-15s.mp4', 'files/samples/sample-17.mp4'),
 ('files/samples/scenio-15s-cut.mp4', 'files/samples/sample-18.mp4'),
 ('files/samples/smilehousedentalcenter-15s.mp4', 'files/samples/sample-19.mp4'),
 ('files/samples/tdc-eg-15s.mp4', 'files/samples/sample-20.mp4'),
 ('files/samples/toothmatedental-15s.mp4', 'files/samples/sample-21.mp4'),
 ('files/samples/xposd-bts-recut.mp4', 'files/samples/sample-22.mp4'),
 ('files/samples/zakariadentalclinic-15s.mp4', 'files/samples/sample-23.mp4'),
 ('files/samples/ufirst-leader-sample.mp4', 'files/samples/sample-24.mp4'),
 ('files/samples/ufirst-leader-sample-CREDITS.txt', 'files/samples/sample-24-CREDITS.txt'),
 ('files/myntmore-v3-sync.mp4', 'files/sample-25.mp4'),
 ('samples/paperlab-fever.mp4', 'samples/product-reel-20s.mp4'),
 ('samples/paperlab-poster.jpg', 'samples/product-reel-20s-poster.jpg'),
]

# safety: no target already exists
for a, b in M:
    if os.path.exists(b):
        raise SystemExit('target exists: ' + b)

for a, b in M:
    if not os.path.exists(a):
        raise SystemExit('missing source: ' + a)
    subprocess.run(['git', 'mv', a, b], check=True)

# rewrite references in every text file in the repo
old_basenames = {}
for a, b in M:
    old_basenames[os.path.basename(a)] = os.path.basename(b)
changed = []
for root, dirs, fs in os.walk('.'):
    if '.git' in root:
        continue
    for f in fs:
        if not f.lower().endswith(('.html', '.md', '.txt', '.json', '.xml', '.js', '.css')):
            continue
        p = os.path.join(root, f)
        try:
            s = open(p, encoding='utf-8').read()
        except UnicodeDecodeError:
            continue
        o = s
        for old, new in old_basenames.items():
            if old in s:
                s = s.replace(old, new)
        if s != o:
            open(p, 'w', encoding='utf-8').write(s)
            changed.append(p)

print('renamed:', len(M))
print('files with rewritten refs:', changed)
