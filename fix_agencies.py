p = 'agencies/index.html'
s = open(p, encoding='utf-8').read()
before = s

reps = [
    # meta description
    ('ريلز جاهزة لعيادات الأسنان باسمكم، ٤٠٠ جنيه للريل، ١٠ ريلز كحد أدنى',
     'ريلز جاهزة لعيادات الأسنان باسمكم، ٥٠ جنيه للريل، على باكدجات ٨ أو ١٦ أو ٢٤ ريل'),
    # h3
    ('<h3>السعر الأساسي: ٤٠٠ جنيه للريل</h3>', '<h3>السعر الأساسي: ٥٠ جنيه للريل</h3>'),
    # table rows
    ('<tr><td>السعر للريل</td><td>٤٠٠ جنيه</td></tr>', '<tr><td>السعر للريل</td><td>٥٠ جنيه</td></tr>'),
    ('<tr><td>الحد الأدنى للطلب</td><td>١٠ ريلز</td></tr>',
     '<tr><td>الباكدجات</td><td>٨ ريلز · ١٦ ريل · ٢٤ ريل</td></tr>'),
    # quantity paragraph
    ('الطلب بيبدأ من ١٠ ريلز، وسعر الريل في الوايت ليبل ٤٠٠ جنيه.',
     'الشغل على باكدجات: ٨ ريلز أو ١٦ أو ٢٤، وسعر الريل في الوايت ليبل ٥٠ جنيه.'),
]
for a, b in reps:
    if a in s:
        s = s.replace(a, b)
        print('OK  ', a[:60])
    else:
        print('MISS', a[:60])

open(p, 'w', encoding='utf-8').write(s)
print('changed:', s != before)
print('leftover 400:', s.count('٤٠٠'), '| leftover 10-reel:', s.count('١٠ ريلز'))
