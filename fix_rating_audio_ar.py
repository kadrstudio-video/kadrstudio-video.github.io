import subprocess, shutil, re

# 1) louder audio, same video stream, same path
shutil.copyfile('/tmp/rating-loud2.mp4', 'files/samples/sample-rating-edit.mp4')
print('video bytes', subprocess.run(['stat','-c','%s','files/samples/sample-rating-edit.mp4'],capture_output=True,text=True).stdout.strip())

# 2) Arabic page: same sample, first in the demo section; footer city
p = 'samples/index.html'
s = open(p, encoding='utf-8').read()

old = ''' <p class="licensed">نماذج على فووتاج توضيحي، مش تصوير عملاء</p>
 <p class="meta">أربع نماذج — ريل ٣٧ ثانية وتلات ريلز قصيرة · نوع المكان والمدة تحت كل واحد</p>
 <div class="grid">'''
new = ''' <p class="licensed">نماذج على فووتاج توضيحي، مش تصوير عملاء</p>
 <p class="meta">خمس نماذج — مونتاج تقييم، ريل ٣٧ ثانية، وتلات ريلز قصيرة · نوع المكان والمدة تحت كل واحد</p>
 <div class="grid">
  <figure>
   <video controls muted loop playsinline preload="metadata" poster="/files/samples/poster-rating-edit.jpg" width="1080" height="1920">
    <source src="/files/samples/sample-rating-edit.mp4" type="video/mp4">
    متصفحك مش بيشغل الفيديو. <a href="/files/samples/sample-rating-edit.mp4">تحميل النموذج</a>.
   </video>
   <figcaption>مونتاج تقييم — نموذج للفورمات. فووتاج توضيحي ودرجات توضيحية، مش شغل عميل.</figcaption>
  </figure>'''
assert old in s
s = s.replace(old, new)

s = s.replace('استوديو كادر · مصر<br>', 'استوديو كادر · القاهرة، مصر<br>')
s = s.replace('نموذج بودكاست قبل وبعد على حلقة منشورة، ونماذج ريلز على فووتاج توضيحي.',
              'نموذج بودكاست قبل وبعد على حلقة منشورة، ونموذج مونتاج تقييم، ونماذج ريلز على فووتاج توضيحي.')
open(p, 'w', encoding='utf-8').write(s)

# 3) English page footer city
p = 'en/samples/index.html'
s = open(p, encoding='utf-8').read()
s = s.replace('<div class="foot">Kadr Studio · Egypt</div>', '<div class="foot">Kadr Studio · Cairo, Egypt</div>')
open(p, 'w', encoding='utf-8').write(s)

for path in ('samples/index.html', 'en/samples/index.html'):
    t = open(path, encoding='utf-8').read()
    print(path, '| videos:', t.count('<video'), '| shadda:', t.count('\u0651'),
          '| rating:', t.count('sample-rating-edit'), '| foot:', re.findall(r'class="foot">[^<]*', t))
