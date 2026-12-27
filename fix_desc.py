p = 'samples/index.html'
s = open(p, encoding='utf-8').read()
a = '<figcaption>ريل عيادة أسنان — ٣٨ ثانية · <b>فووتاج مرخّص (Pixabay) — مش تصوير عميل</b></figcaption>'
b = '<figcaption>ريل عيادة طبية — ٣٨ ثانية · <b>فووتاج مرخّص (Pixabay) — مش تصوير عميل</b></figcaption>'
assert a in s, 'ar caption not found'
open(p, 'w', encoding='utf-8').write(s.replace(a, b, 1))
print('ar updated')

p = 'en/samples/index.html'
s = open(p, encoding='utf-8').read()
a = '<figcaption>Dental clinic reel — 38s · licensed stock footage (Pixabay), not client work</figcaption>'
b = '<figcaption>Medical clinic reel — 38s · licensed stock footage (Pixabay), not client work</figcaption>'
assert a in s, 'en caption not found'
open(p, 'w', encoding='utf-8').write(s.replace(a, b, 1))
print('en updated')
