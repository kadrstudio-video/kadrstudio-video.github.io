# -*- coding: utf-8 -*-
import re, glob, os

PROTECT = 'فويس أوفر بممثل صوت'

def fix_ar_vo(s):
    s = s.replace(PROTECT, '\x00PROT\x00')
    s = s.replace('الفويس أوفر المصري', 'الفويس أوفر بصوت مولّد')
    s = s.replace('فويس أوفر مصري', 'فويس أوفر بصوت مولّد')
    s = s.replace('فويس أوفر عربي', 'فويس أوفر مولّد بالعربي')
    s = s.replace('فويس أوفر إنجليزي', 'فويس أوفر مولّد بالإنجليزي')
    s = re.sub(r'فويس أوفر(?! بصوت مولّد| مولّد)', 'فويس أوفر بصوت مولّد', s)
    s = s.replace('\x00PROT\x00', PROTECT)
    return s

def fix_en_vo(s):
    s = s.replace('Egyptian Arabic voice-over', 'synthesised Arabic voice-over')
    s = re.sub(r'(?<!synthesised )(?<!synthesised Arabic )Arabic voice-over', 'synthesised Arabic voice-over', s)
    s = re.sub(r'(?<!synthesised )(?<!synthesised Arabic )[Vv]oice-over', lambda m: 'synthesised voice-over' if m.group(0)[0].islower() else 'Synthesised voice-over', s)
    return s

# ---- 1) voice-over accuracy everywhere
changed = {}
for p in glob.glob('**/*.html', recursive=True):
    s0 = open(p, encoding='utf-8').read()
    s = s0
    if 'فويس أوفر' in s:
        s = fix_ar_vo(s)
    if 'voice-over' in s.lower():
        s = fix_en_vo(s)
    if s != s0:
        open(p, 'w', encoding='utf-8').write(s)
        changed[p] = 'voice-over'

# ---- 2) script claims
SCRIPT = [
 ('work/index.html',
  'شوريل الاستوديو، ٦٢ ثانية: سكريبت وكابشن ومونتاج من عندنا على فوتاج توضيحي.',
  'شوريل الاستوديو، ٦٢ ثانية: المونتاج والإيقاع والتزامن بإيد، والسكريبت والكابشن بمساعدة الذكاء الاصطناعي، على فوتاج توضيحي.'),
 ('gallery/index.html',
  'السكريبت والكابشن والمونتاج من استوديو كادر، على فوتاج توضيحي.',
  'المونتاج والإيقاع والتزامن بإيد، والسكريبت والكابشن بمساعدة الذكاء الاصطناعي، على فوتاج توضيحي.'),
 ('gallery/index.html',
  'دي مقتطفات من شغلنا: السكريبت والكابشن والمونتاج من الاستوديو، على فوتاج توضيحي.',
  'دي مقتطفات من شغلنا: المونتاج والإيقاع والتزامن بإيد، والسكريبت والكابشن بمساعدة الذكاء الاصطناعي، على فوتاج توضيحي.'),
 ('samples/index.html',
  'سكريبت وكابشن محروق ومونتاج من عندنا على فوتاج توضيحي',
  'مونتاج وإيقاع وتزامن بإيد، وسكريبت وكابشن محروق بمساعدة الذكاء الاصطناعي، على فوتاج توضيحي'),
 ('samples/index.html',
  'سكريبت مكتوب لكل فيديو، إيقاع في أول ثانيتين، وكابشن محروق جوه الصورة.',
  'سكريبت بمساعدة الذكاء الاصطناعي لكل فيديو، إيقاع في أول ثانيتين، وكابشن محروق جوه الصورة.'),
 ('en/gallery/index.html',
  'Script, captions and edit by us, on illustrative footage, not client work.',
  'Cut and finished by hand; script and captions drafted with AI. Illustrative footage, not client work.'),
 ('en/gallery/index.html',
  'Script, captions and edit by Kadr Studio, on illustrative footage, not client work.',
  'Cut and finished by hand; script and captions drafted with AI. Illustrative footage, not client work.'),
 ('en/gallery/index.html',
  'Excerpts of our work: script, captions and edit by the studio, on illustrative footage.',
  'Excerpts of our work: cut and finished by hand, script and captions drafted with AI, on illustrative footage.'),
 ('en/samples/index.html',
  'Six samples · script, edit and burned-in captions by us',
  'Six samples · cut and finished by hand; script and captions drafted with AI'),
]
for path, old, new in SCRIPT:
    s = open(path, encoding='utf-8').read()
    if old in s:
        open(path, 'w', encoding='utf-8').write(s.replace(old, new))
        changed[path] = changed.get(path, '') + '+script'
    else:
        print('MISS script:', path, old[:50])

# ---- 3) white-label renders
WL = [
 ('white-label/index.html',
  'الصفحة دي فيها رندرات عملناها بنفسنا — مونتاج وكابشن وجرافيك.',
  'الصفحة دي فيها رندرات مولّدة بمساعدة الذكاء الاصطناعي، والمونتاج والكابشن والجرافيك من عندنا.'),
 ('white-label/index.html',
  'Renders we made ourselves: edit, captions and graphics.',
  'Renders generated with AI help; edit, captions and graphics by us.'),
]
for path, old, new in WL:
    s = open(path, encoding='utf-8').read()
    if old in s:
        open(path, 'w', encoding='utf-8').write(s.replace(old, new))
        changed[path] = changed.get(path, '') + '+wl'
    else:
        print('MISS wl:', path, old[:40])

# ---- 4) free-offer L1 accuracy in 18 languages
L1 = {
 'ar': ('كليب واحد من موبايلك، وإحنا بنكتب السكريبت والكابشن ونعمل المونتاج.',
        'كليب واحد من موبايلك، وإحنا بنعمل المونتاج والإيقاع والتزامن، والسكريبت والكابشن بمساعدة الذكاء الاصطناعي.'),
 'en': ('One clip from your phone. We write the script and captions and do the edit.',
        'One clip from your phone. We cut and finish it; script and captions are drafted with AI.'),
 'de': ('Ein Clip von deinem Handy. Wir schreiben Skript und Untertitel und machen den Schnitt.',
        'Ein Clip von deinem Handy. Schnitt, Tempo und Timing machen wir; Skript und Untertitel entstehen mit KI-Unterstützung.'),
 'es': ('Un clip desde tu móvil. Nosotros escribimos el guion y los subtítulos y hacemos el montaje.',
        'Un clip desde tu móvil. El montaje, el ritmo y la sincronización los hacemos nosotros; el guion y los subtítulos se redactan con IA.'),
 'fr': ('Un clip depuis votre téléphone. Nous écrivons le script et les sous-titres et faisons le montage.',
        'Un clip depuis votre téléphone. Le montage, le rythme et la synchronisation sont faits par nous ; le script et les sous-titres sont rédigés avec l\'aide de l\'IA.'),
 'hi': ('आपके फ़ोन से एक क्लिप। स्क्रिप्ट और कैप्शन हम लिखते हैं, एडिट भी हम करते हैं।',
        'आपके फ़ोन से एक क्लिप। कट, रिदम और सिंक हम करते हैं; स्क्रिप्ट और कैप्शन AI की मदद से तैयार होते हैं।'),
 'id': ('Satu klip dari ponsel Anda. Kami yang menulis skrip dan takarir serta mengerjakan editannya.',
        'Satu klip dari ponsel Anda. Potongan, tempo, dan sinkronisasi kami kerjakan; skrip dan takarir disusun dengan bantuan AI.'),
 'it': ('Una clip dal tuo telefono. Scriviamo noi il copione e i sottotitoli e facciamo il montaggio.',
        'Una clip dal tuo telefono. Montaggio, ritmo e sincronizzazione li facciamo noi; copione e sottotitoli sono redatti con l\'aiuto dell\'IA.'),
 'ja': ('スマホで撮ったクリップ1本で大丈夫です。台本と字幕はこちらで書き、編集も行います。',
        'スマホのクリップ1本で大丈夫です。カット・テンポ・同期は手作業で行い、台本と字幕はAIの補助で作成します。'),
 'ko': ('휴대폰으로 찍은 클립 하나면 됩니다. 대본과 자막은 저희가 쓰고 편집도 저희가 합니다.',
        '휴대폰으로 찍은 클립 하나면 됩니다. 컷·템포·싱크는 직접 하고, 대본과 자막은 AI의 도움을 받아 작성합니다.'),
 'ms': ('Satu klip dari telefon anda. Kami tulis skrip dan sari kata serta buat suntingan.',
        'Satu klip dari telefon anda. Potongan, tempo dan penyegerakan kami buat; skrip dan sari kata disediakan dengan bantuan AI.'),
 'nl': ('Eén clip van je telefoon. Wij schrijven het script en de ondertitels en doen de montage.',
        'Eén clip van je telefoon. Montage, tempo en timing doen wij; script en ondertitels worden met AI-hulp opgesteld.'),
 'pl': ('Jeden klip z telefonu. Scenariusz i napisy piszemy my, montaż też robimy my.',
        'Jeden klip z telefonu. Cięcie, tempo i synchronizację robimy sami; scenariusz i napisy powstają z pomocą AI.'),
 'pt': ('Um clipe do seu celular. Nós escrevemos o roteiro e as legendas e fazemos a edição.',
        'Um clipe do seu celular. Corte, ritmo e sincronia somos nós que fazemos; roteiro e legendas são redigidos com ajuda de IA.'),
 'ru': ('Один клип с телефона. Сценарий и субтитры пишем мы, монтаж тоже делаем мы.',
        'Один клип с телефона. Монтаж, темп и синхронизацию делаем мы; сценарий и субтитры готовятся с помощью ИИ.'),
 'tr': ('Telefonunuzdan bir klip yeter. Senaryoyu ve altyazıları biz yazıyor, kurguyu biz yapıyoruz.',
        'Telefonunuzdan bir klip yeter. Kurgu, tempo ve senkronu biz yapıyoruz; senaryo ve altyazılar yapay zekâ desteğiyle hazırlanıyor.'),
 'zh': ('用手机拍一条素材即可。脚本和字幕由我们写，剪辑也由我们做。',
        '用手机拍一条素材即可。剪辑、节奏和同步由我们手工完成；脚本和字幕借助 AI 起草。'),
}
for lang, (old, new) in L1.items():
    for path in (['index.html', 'ar/index.html'] if lang == 'ar' else ['%s/index.html' % lang]):
        s = open(path, encoding='utf-8').read()
        if old in s:
            open(path, 'w', encoding='utf-8').write(s.replace(old, new))
            changed[path] = changed.get(path, '') + '+offer'
        else:
            print('MISS l1:', path)

# ---- 5) the human-narrator clause on the pages the parent named
NOTE_AR = ('\n <p style="margin:12px 0 0;font-size:15px;opacity:.9">'
           'الفويس أوفر بصوت مولّد. ولو عايز معلّق بشري، ده بيتحدد في العرض.</p>\n')
NOTE_EN = ('\n <p style="margin:12px 0 0;font-size:15px;opacity:.9">'
           'Voice-over is synthesised (TTS). A human narrator can be arranged.</p>\n')

def insert_after_first(path, marker, note, label):
    s = open(path, encoding='utf-8').read()
    if note.strip() in s:
        print('note already:', path); return
    i = s.find(marker)
    if i < 0:
        print('MISS anchor:', path, label); return
    j = i + len(marker)
    s = s[:j] + note + s[j:]
    open(path, 'w', encoding='utf-8').write(s)
    changed[path] = changed.get(path, '') + '+note'

insert_after_first('index.html', '<div class="free-offer"', NOTE_AR, 'root')
insert_after_first('dental-video-prices/index.html', 'وإيه اللي م�', NOTE_AR, 'dental-prices') if False else None

# dental-video-prices: after the intro paragraph in main
s = open('dental-video-prices/index.html', encoding='utf-8').read()
m = re.search(r'(<p>السعر مش لغز[^\n]*</p>\n)', s)
if m and NOTE_AR.strip() not in s:
    s = s.replace(m.group(1), m.group(1) + NOTE_AR, 1)
    open('dental-video-prices/index.html', 'w', encoding='utf-8').write(s)
    changed['dental-video-prices/index.html'] = changed.get('dental-video-prices/index.html', '') + '+note'
elif not m:
    print('MISS dental anchor')

# offers: after the intro paragraph
for path, marker_re, note in [
    ('offers/index.html', r'(<p[^>]*>[^\n]*<[^\n]*</p>\n)', NOTE_AR),
    ('offers/en/index.html', r'(<p[^>]*>[^\n]*<[^\n]*</p>\n)', NOTE_EN),
    ('en/index.html', r'(<div class="free-offer")', NOTE_EN),
]:
    s = open(path, encoding='utf-8').read()
    if note.strip() in s:
        print('note already:', path); continue
    if path.startswith('en/index.html'):
        i = s.find(marker_re.strip('()'))
        if i < 0:
            print('MISS anchor:', path); continue
        s = s[:i] + note + s[i:]
    else:
        m = re.search(marker_re, s)
        if not m:
            print('MISS anchor:', path); continue
        s = s[:m.end()] + note + s[m.end():]
    open(path, 'w', encoding='utf-8').write(s)
    changed[path] = changed.get(path, '') + '+note'

print('files changed:', len(changed))
for p in sorted(changed): print(' ', p, changed[p])
