import shutil, os, re

# 1) media + sources file into the repo
shutil.copyfile('/downloads/podcast-before-after-442c2ff8.mp4', 'samples/podcast-before-after.mp4')
shutil.copyfile('/downloads/podcast-before-after-poster-cd3bd22c.jpg', 'samples/podcast-before-after-poster.jpg')
shutil.copyfile('/downloads/podcast-before-after-SOURCES-52f0e49b.md', 'samples/podcast-before-after-SOURCES.md')

# 2) Arabic page
ar = open('/downloads/podcast-editing-index-0678cbe2.html', encoding='utf-8').read()

# hreflang: match the gallery convention (ar / en / x-default)
ar = ar.replace(
 '<link rel="alternate" hreflang="en" href="https://kadrstudio-video.github.io/en/podcast-editing/">',
 '<link rel="alternate" hreflang="ar" href="https://kadrstudio-video.github.io/podcast-editing/">\n'
 '<link rel="alternate" hreflang="en" href="https://kadrstudio-video.github.io/en/podcast-editing/">\n'
 '<link rel="alternate" hreflang="x-default" href="https://kadrstudio-video.github.io/podcast-editing/">')

# Arabic text rules: no shadda, no Latin words in the Arabic prose
ar = ar.replace(
 '<p>عيّنة ٦٢ ثانية من حلقة مرخّصة Creative Commons. فوق: التسجيل الخام. تحت: بعد التنضيف والكابشن.</p>',
 '<p>نموذج ٦٢ ثانية من حلقة إذاعية منشورة تحت رخصة المشاع الإبداعي. فوق: التسجيل الخام. تحت: بعد التنضيف والكابشن.</p>')
ar = ar.replace(
 'متصفحك مش بيشغّل الفيديو. <a href="/samples/podcast-before-after.mp4">حمّل العيّنة</a>.',
 'متصفحك مش بيشغل الفيديو. <a href="/samples/podcast-before-after.mp4">تحميل النموذج</a>.')
ar = ar.replace(
 '<p style="font-size:14px;color:#5C615C;text-align:center">Demo edit of a Creative Commons episode — Hacker Public Radio #4900 — not client work.</p>',
 '<p style="font-size:14px;color:#5C615C;text-align:center">نموذج توضيحي من حلقة إذاعية منشورة تحت رخصة المشاع الإبداعي، مش تصوير عميل. '
 '<a href="/samples/podcast-before-after-SOURCES.md">المصدر والترخيص</a>.</p>')

os.makedirs('podcast-editing', exist_ok=True)
open('podcast-editing/index.html', 'w', encoding='utf-8').write(ar)

# 3) English page (new)
en = open('/downloads/en-podcast-editing-index-2db261d5.html', encoding='utf-8').read()
en = en.replace(
 '<link rel="alternate" hreflang="ar" href="https://kadrstudio-video.github.io/podcast-editing/">',
 '<link rel="alternate" hreflang="ar" href="https://kadrstudio-video.github.io/podcast-editing/">\n'
 '<link rel="alternate" hreflang="en" href="https://kadrstudio-video.github.io/en/podcast-editing/">\n'
 '<link rel="alternate" hreflang="x-default" href="https://kadrstudio-video.github.io/podcast-editing/">')
en = en.replace(
 '<p style="font-size:14px;color:#5C615C;text-align:center">Demo edit of a Creative Commons episode — Hacker Public Radio #4900 — not client work.</p>',
 '<p style="font-size:14px;color:#5C615C;text-align:center">Demo edit of a Creative Commons episode (CC BY-SA 4.0) — Hacker Public Radio #4900 — not client work. '
 '<a href="/samples/podcast-before-after-SOURCES.md">Source and licence</a>.</p>')
os.makedirs('en/podcast-editing', exist_ok=True)
open('en/podcast-editing/index.html', 'w', encoding='utf-8').write(en)

# 4) sitemap: the new English page
sm = open('sitemap.xml', encoding='utf-8').read()
if 'en/podcast-editing' not in sm:
    sm = sm.replace(
      '<loc>https://kadrstudio-video.github.io/podcast-editing/</loc>',
      '<loc>https://kadrstudio-video.github.io/podcast-editing/</loc>\n'
      ' <loc>https://kadrstudio-video.github.io/en/podcast-editing/</loc>')
    open('sitemap.xml', 'w', encoding='utf-8').write(sm)

print('sitemap urls:', sm.count('<loc>'))
print('ar shadda:', ar.count('\u0651'), '(was 11)')
print('video tag ar:', '<video' in ar, '| poster path:', '/samples/podcast-before-after-poster.jpg' in ar)
print('en exists:', os.path.exists('en/podcast-editing/index.html'))
