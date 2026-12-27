import re

# ---------- AR /samples/ ----------
p = 'samples/index.html'
s = open(p, encoding='utf-8').read()

# 1) drop reel-raw figure from section 1
s2, n = re.subn(r'\s*<figure>(?:(?!</figure>).)*?reel-raw\.mp4(?:(?!</figure>).)*?</figure>', '', s, count=1, flags=re.S)
print('ar reel-raw removed', n)
s = s2

# 2) meta line: five -> four in section 1
s = s.replace('<p class="meta">خمس نماذج — ريل ٣٨ ثانية وتلات ريلز قصيرة وواحد ٣٠ ثانية · نوع المكان والمدة تحت كل واحد</p>',
              '<p class="meta">أربع نماذج — ريل ٣٨ ثانية وتلات ريلز قصيرة · نوع المكان والمدة تحت كل واحد</p>')

# 3) reel-kadr caption line: add the showreel label
s = s.replace('<p class="note">ده الريل اللي بيوضح طريقة الشغل: سكريبت مكتوب لكل فيديو، إيقاع في أول ثانيتين، وكابشن محروق جوه الصورة.</p>',
              '<p class="note"><b>شوريل · كابشن عربي.</b> ده الريل اللي بيوضح طريقة الشغل: سكريبت مكتوب لكل فيديو، إيقاع في أول ثانيتين، وكابشن محروق جوه الصورة.</p>')

# 4) drop the paperlab product section entirely (it moves to /work/)
s2, n = re.subn(r'\s*<section>\s*<h2>٣\) ريل ٢٠ ثانية — بيتش منتج</h2>.*?</section>', '', s, count=1, flags=re.S)
print('ar paperlab section removed', n)
s = s2
open(p, 'w', encoding='utf-8').write(s)
print('AR videos now', s.count('<video'), '| paperlab refs', s.count('paperlab'))

# ---------- EN /en/samples/ ----------
p = 'en/samples/index.html'
s = open(p, encoding='utf-8').read()
fig = '''   <figure>
    <video controls muted loop playsinline preload="metadata" poster="/files/reel-kadr-poster.jpg" width="1080" height="1920">
     <source src="/files/reel-kadr.mp4" type="video/mp4">
     Your browser cannot play this video. <a href="/files/reel-kadr.mp4">Download it</a>.
    </video>
    <figcaption>Showreel · Arabic captions · 61.9 seconds</figcaption>
   </figure>
'''
anchor = '  </div>\n  <p class="own">'
assert anchor in s, 'en grid close missing'
s = s.replace(anchor, fig + anchor, 1)
s = s.replace('<p>Four samples. Open without signing up; every sample says what it is underneath.</p>',
              '<p>Five samples. Open without signing up; every sample says what it is underneath.</p>')
s = s.replace('<p class="meta">Four samples · script, edit and burned-in captions by us</p>',
              '<p class="meta">Five samples · script, edit and burned-in captions by us</p>')
open(p, 'w', encoding='utf-8').write(s)
print('EN videos now', s.count('<video'))

# ---------- /work/ : add the paperlab product reel ----------
p = 'work/index.html'
s = open(p, encoding='utf-8').read()
if 'paperlab-fever' not in s:
    block = ''' <section class="reel">
 <h2>ريل منتج — ٢٠ ثانية</h2>
 <video controls playsinline preload="metadata" poster="/samples/paperlab-poster.jpg" width="1920" height="1080" style="max-width:100%;height:auto;aspect-ratio:16/9;background:#0F3D2E">
 <source src="/samples/paperlab-fever.mp4" type="video/mp4">
 متصفحك مش بيشغّل الفيديو.
 </video>
 <p style="font-size:14px;color:#5C615C;margin-top:10px">بيتش منتج ١٩٢٠×١٠٨٠، ٢٠ ثانية: مونتاج وصوت كامل — منتج مش عيادة.</p>
 </section>
'''
    i = s.index('<section class="topic">')
    s = s[:i] + block + s[i:]
    open(p, 'w', encoding='utf-8').write(s)
    print('work: paperlab added')
else:
    print('work: already has paperlab')
