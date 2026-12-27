p = 'samples/index.html'
s = open(p, encoding='utf-8').read()
fig = '''  <figure>
   <video controls playsinline preload="metadata" poster="/files/samples/poster-kadr-dental.jpg" width="1080" height="1920">
    <source src="/files/samples/kadr-dental.mp4" type="video/mp4">
    متصفحك مش بيشغل الفيديو. <a href="/files/samples/kadr-dental.mp4">تحميل المقطع</a>.
   </video>
   <figcaption>ريل عيادة أسنان — ٣٨ ثانية · <b>فووتاج توضيحي، مش تصوير عميل</b></figcaption>
  </figure>
'''
anchor = '  <figure>\n   <video controls playsinline preload="metadata" poster="/files/samples/poster-implant.jpg"'
assert anchor in s, 'anchor missing'
assert 'kadr-dental.mp4' not in s, 'already there'
s = s.replace(anchor, fig + anchor, 1)
s = s.replace('<p class="meta">أربع نماذج — تلات ريلز قصيرة وواحد ٣٠ ثانية',
              '<p class="meta">خمس نماذج — ريل ٣٨ ثانية وتلات ريلز قصيرة وواحد ٣٠ ثانية')
open(p, 'w', encoding='utf-8').write(s)
print('ar inserted; videos:', s.count('<video'))

p = 'en/samples/index.html'
s = open(p, encoding='utf-8').read()
fig = '''   <figure>
    <video controls muted loop playsinline preload="metadata" poster="/files/samples/poster-kadr-dental.jpg" width="1080" height="1920">
     <source src="/files/samples/kadr-dental.mp4" type="video/mp4">
     Your browser cannot play this video. <a href="/files/samples/kadr-dental.mp4">Download it</a>.
    </video>
    <figcaption>Dental clinic reel — 38s · illustrative footage, not client work</figcaption>
   </figure>
'''
anchor = '   <figure>\n    <video controls muted loop playsinline preload="metadata" poster="/en/samples/poster-implant.jpg"'
assert anchor in s, 'en anchor missing'
assert 'kadr-dental.mp4' not in s, 'en already there'
s = s.replace(anchor, fig + anchor, 1)
s = s.replace('<p>Three samples. Open without signing up; every sample says what it is underneath.</p>',
              '<p>Four samples. Open without signing up; every sample says what it is underneath.</p>')
s = s.replace('<p class="meta">Three samples · script, edit and burned-in captions by us</p>',
              '<p class="meta">Four samples · script, edit and burned-in captions by us</p>')
open(p, 'w', encoding='utf-8').write(s)
print('en inserted; videos:', s.count('<video'))
