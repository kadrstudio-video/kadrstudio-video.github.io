import io

AR = ''' <section class="offer">
  <div class="meta">
   <span class="tag">يوتيوب</span>
   <h2>مونتاج فيديوهات يوتيوب طويلة + شورتس</h2>
   <ul>
   <li>بناخد الحلقة الخام ونرجّعها مونتاج جاهز للنشر</li>
   <li>ومعاها شورتس مقطوعة من نفس الحلقة</li>
   <li>التسليم ٤٨ ساعة</li>
  </ul>
   <p class="when">السعر بعد ما نعرف حجم الشغل: مدة الحلقة وعدد الشورتس، وبيتبعت في عرض مكتوب قبل ما نبدأ.</p>
  </div>
  <div class="side">
   <p class="big">بعد ما نعرف حجم الشغل</p>
   <a class="cta" href="#contact">اطلب مونتاج يوتيوب</a>
  </div>
 </section>
'''

EN = ''' <section class="offer">
  <div class="meta">
   <span class="tag">YouTube</span>
   <h2>Long-form YouTube editing + shorts</h2>
   <ul>
   <li>We take the raw episode and return it edited, ready to publish</li>
   <li>With shorts cut from the same episode</li>
   <li>48-hour delivery</li>
  </ul>
   <p class="when">The price comes after we know the size of the job - episode length and number of shorts - in a written quote before we start.</p>
  </div>
  <div class="side">
   <p class="big">Quoted after we see the job</p>
   <a class="cta" href="#contact">Ask for YouTube editing</a>
  </div>
 </section>
'''

anchor = '<section class="offer" id="contact"'

for path, block in (('offers/index.html', AR), ('offers/en/index.html', EN)):
    s = open(path, encoding='utf-8').read()
    if 'شورتس' in s or 'YouTube editing + shorts' in s:
        print('already there:', path); continue
    i = s.index(anchor)
    s = s[:i] + block + s[i:]
    open(path, 'w', encoding='utf-8').write(s)
    print('inserted:', path, 'bytes now', len(s.encode()))
