import re

# ---------- English page ----------
p = 'en/samples/index.html'
s = open(p, encoding='utf-8').read()

old_head = '<p>Five samples. Open without signing up; every sample says what it is underneath.</p>'
new_head = ('<p>We edit reels, shorts and long-form YouTube: you send the footage, we send back a finished cut. '
            'Reels and shorts in 48 hours; a long episode in 4 working days.</p>')
assert old_head in s
s = s.replace(old_head, new_head)

# top warning box becomes the demo section's label
assert '<p class="licensed">Illustrative footage, not client work</p>\n' in s
s = s.replace('<p class="licensed">Illustrative footage, not client work</p>\n\n ', '')

old_open = ''' <section>
  <h2>1) Dental reels</h2>
  <p class="meta">Five samples · script, edit and burned-in captions by us</p>'''
new_open = ''' <section>
  <h2>1) Real footage, real edit</h2>
  <p class="meta">A real podcast episode, cut and cleaned by us — the same audio before and after</p>
  <figure>
   <video controls playsinline preload="metadata" poster="/samples/podcast-before-after-poster.jpg" width="1080" height="1920" style="max-width:340px;margin:0 auto">
    <source src="/samples/podcast-before-after.mp4" type="video/mp4">
    Your browser cannot play this video. <a href="/samples/podcast-before-after.mp4">Download it</a>.
   </video>
   <figcaption>Podcast episode — 62 seconds before/after · raw recording first, cleaned and captioned from the fourth second · <b>published under a Creative Commons licence, not client work</b> · <a href="/samples/podcast-before-after-SOURCES.md">source and licence</a></figcaption>
  </figure>
 </section>

 <section>
  <h2>2) Reels — demo edits</h2>
  <p class="licensed">Demo edits on illustrative footage, not client work</p>
  <p class="meta">Five samples · script, edit and burned-in captions by us</p>'''
assert old_open in s
s = s.replace(old_open, new_open)

s = s.replace('<p class="own">Your clinic\'s video is made from your own footage</p>',
              '<p class="own">Your video is made from your own footage</p>')

s = s.replace('"description":"Editing samples from Kadr Studio: three dental reels and two short vertical edits. Illustrative footage, not client work. No signup needed."',
              '"description":"Editing samples from Kadr Studio: a real podcast before/after edit on a published episode, plus demo reels on illustrative footage. No signup needed."')
s = re.sub(r'<meta name="description" content="[^"]*">',
           '<meta name="description" content="Editing samples from Kadr Studio: a real podcast before/after edit on a published episode, plus demo reels on illustrative footage. No signup needed.">', s, count=1)
open(p, 'w', encoding='utf-8').write(s)

# ---------- Arabic page ----------
p = 'samples/index.html'
s = open(p, encoding='utf-8').read()

old_head = '<p>تفتح من غير تسجيل ومن غير إيميل. كل نموذج مكتوب تحته نوع المكان ومدته.</p>'
new_head = ('<p>بنعمل مونتاج ريلز وشورتس وحلقات يوتيوب طويلة: تبعتلنا الفوتاج، ونرجعلَك نسخة جاهزة للنشر — '
            '٤٨ ساعة للريل والشورت، و٤ أيام عمل للحلقة الطويلة.</p>')
assert old_head in s
s = s.replace(old_head, new_head)

old_open = '''<section>
 <p class="licensed">فوتاج توضيحي، مش تصوير عملاء</p>
 <h2>١) نماذج مونتاج — ريلز عمودية</h2>'''
new_open = '''<section>
 <h2>١) شغل حقيقي على تسجيل حقيقي</h2>
 <p class="meta">حلقة بودكاست ٦٢ ثانية — نفس الصوت قبل المونتاج وبعده</p>
 <figure>
  <video controls playsinline preload="metadata" poster="/samples/podcast-before-after-poster.jpg" width="1080" height="1920" style="max-width:340px;margin:0 auto">
   <source src="/samples/podcast-before-after.mp4" type="video/mp4">
   متصفحك مش بيشغل الفيديو. <a href="/samples/podcast-before-after.mp4">تحميل النموذج</a>.
  </video>
  <figcaption>بودكاست — ٦٢ ثانية قبل وبعد · التسجيل الخام الأول، ومن الثانية الرابعة بعد التنضيف والكابشن · <b>حلقة منشورة تحت رخصة المشاع الإبداعي، مش تصوير عميل</b> · <a href="/samples/podcast-before-after-SOURCES.md">المصدر والترخيص</a></figcaption>
 </figure>
</section>

<section>
 <h2>٢) نماذج مونتاج — ريلز عمودية</h2>
 <p class="licensed">نماذج على فووتاج توضيحي، مش تصوير عملاء</p>'''
assert old_open in s
s = s.replace(old_open, new_open)

s = s.replace('<h2>٢) ريل كادر — ٦٢ ثانية</h2>', '<h2>٣) ريل كادر — ٦٢ ثانية</h2>')
s = s.replace('<p class="own">فيديو عيادتك بيتعمل من تصويرك</p>', '<p class="own">فيديوك بيتعمل من تصويرك</p>')

newdesc = 'نماذج مونتاج من شغل استوديو كادر: نموذج بودكاست قبل وبعد على حلقة منشورة، ونماذج ريلز على فووتاج توضيحي. الصفحة تفتح من غير تسجيل.'
s = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % newdesc, s, count=1)
s = s.replace('"description":"نماذج مونتاج من شغل استوديو كادر: نموذجين لريل عمودي، ريل كادر ٦٠ ثانية، عينتين بودكاست قبل وبعد، وريل جاهز للنشر. الصفحة تفتح من غير تسجيل."',
              '"description":"%s"' % newdesc)
open(p, 'w', encoding='utf-8').write(s)

for path in ('en/samples/index.html', 'samples/index.html'):
    t = open(path, encoding='utf-8').read()
    print(path, '| videos:', t.count('<video'), '| shadda:', t.count('\u0651'), '| licensed boxes:', t.count('class="licensed"'))
