import subprocess

# replace the file (same path the pages read)
subprocess.run(['cp', '/downloads/kadr_dental_v4-30a1276b.mp4', 'files/samples/kadr-dental.mp4'], check=True)
# fresh poster from the new cut
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '2', '-i', 'files/samples/kadr-dental.mp4',
                '-frames:v', '1', '-q:v', '3', 'files/samples/poster-kadr-dental.jpg'], check=True)
print('file + poster replaced')

# durations in the captions: 38 -> 37
p = 'samples/index.html'
s = open(p, encoding='utf-8').read()
a = '<figcaption>ريل عيادة طبية — ٣٨ ثانية · <b>فووتاج مرخّص (Pixabay) — مش تصوير عميل</b></figcaption>'
b = '<figcaption>ريل عيادة طبية — ٣٧ ثانية · <b>فووتاج مرخّص (Pixabay) — مش تصوير عميل</b></figcaption>'
assert a in s, 'ar caption missing'
open(p, 'w', encoding='utf-8').write(s.replace(a, b, 1))
print('ar caption 37')

p = 'en/samples/index.html'
s = open(p, encoding='utf-8').read()
a = '<figcaption>Medical clinic reel — 38s · licensed stock footage (Pixabay), not client work</figcaption>'
b = '<figcaption>Medical clinic reel — 37s · licensed stock footage (Pixabay), not client work</figcaption>'
assert a in s, 'en caption missing'
open(p, 'w', encoding='utf-8').write(s.replace(a, b, 1))
print('en caption 37')

# the section meta line on the ar page mentions ٣٨ too
p = 'samples/index.html'
s = open(p, encoding='utf-8').read()
s = s.replace('أربع نماذج — ريل ٣٨ ثانية', 'أربع نماذج — ريل ٣٧ ثانية')
open(p, 'w', encoding='utf-8').write(s)
print('ar meta 37; leftover ٣٨:', s.count('٣٨'))
