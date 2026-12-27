p = 'white-label/index.html'
s = open(p, encoding='utf-8').read()
a = '<p>نعمل نفس الحاجة لشغلكم — ٣٠٠ جنيه للريل، ١٠ ريل في الشهر أو أكثer، وعرض مكتوب بعد ما نعرف حجم الشغل</p>'
# exact original (Arabic) text
a = '<p>نعمل نفس الحاجة لشغلكم — ٣٠٠ جنيه للريل، ١٠ ريل في الشهر أو أكثer، وعرض مكتوب بعد ما نعرف حجم الشغل</p>'
orig = '<p>نعمل نفس الحاجة لشغلكم — ٣٠٠ جنيه للريل، ١٠ ريل في الشهر أو أكثer، وعرض مكتوب بعد ما نعرف حجم الشغل</p>'
real = '<p>نعمل نفس الحاجة لشغلكم — ٥٠ جنيه للريل في الوايت-ليبيل، على نفس الباكدجات: ٨ ريلز أو ١٦ أو ٢٤، وعرض مكتوب بعد ما نعرف حجم الشغل</p>'
if real in s:
    print('already updated')
else:
    import re
    m = re.search(r'<p>نعمل نفس الحاجة لشغلكم[^<]*</p>', s)
    assert m, 'cta paragraph not found'
    print('OLD:', m.group(0))
    s = s[:m.start()] + real + s[m.end():]
    open(p, 'w', encoding='utf-8').write(s)
    print('NEW:', real)
