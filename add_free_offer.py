# -*- coding: utf-8 -*-
import urllib.parse

SUBJ_DEFAULT = "Raw clip - 48-hour edit offer"

T = {
 'ar': dict(
   h="ابعت كليب خام. هرجعلك مونتاج كامل في ٤٨ ساعة — أول واحد مجانًا.",
   l1="كليب واحد من موبايلك، وإحنا بنكتب السكريبت والكابشن ونعمل المونتاج.",
   l2="يرجعلك في ٤٨ ساعة، جاهز للنشر على إنستجرام وتيك توك وشورتس.",
   l3="من غير أي التزام: تبعت الكليب، تستلم النسخة، وقرارك بعدها.",
   btn="ابعت الكليب على الإيميل",
   subj="كليب خام — عرض المونتاج في ٤٨ ساعة"),
 'en': dict(
   h="Send one raw clip. We send back a full edit in 48 hours — the first one is free.",
   l1="One clip from your phone. We write the script and captions and do the edit.",
   l2="Back in 48 hours, ready to post on Instagram, TikTok and Shorts.",
   l3="No commitment: send the clip, get the edit, decide after.",
   btn="Send the clip by email",
   subj="Raw clip - 48-hour edit offer"),
 'de': dict(
   h="Schick einen Rohclip. Wir liefern den fertigen Schnitt in 48 Stunden — der erste ist gratis.",
   l1="Ein Clip von deinem Handy. Wir schreiben Skript und Untertitel und machen den Schnitt.",
   l2="Zurück in 48 Stunden, fertig für Instagram, TikTok und Shorts.",
   l3="Ohne Verpflichtung: Clip senden, Schnitt bekommen, danach entscheiden.",
   btn="Clip per E-Mail senden",
   subj="Rohclip - Angebot: Schnitt in 48 Stunden"),
 'es': dict(
   h="Envía un clip en bruto. Te devolvemos el montaje completo en 48 horas — el primero es gratis.",
   l1="Un clip desde tu móvil. Nosotros escribimos el guion y los subtítulos y hacemos el montaje.",
   l2="De vuelta en 48 horas, listo para Instagram, TikTok y Shorts.",
   l3="Sin compromiso: envías el clip, recibes el montaje y decides después.",
   btn="Enviar el clip por correo",
   subj="Clip en bruto - oferta de montaje en 48 horas"),
 'fr': dict(
   h="Envoyez un clip brut. On vous renvoie le montage complet en 48 heures — le premier est offert.",
   l1="Un clip depuis votre téléphone. Nous écrivons le script et les sous-titres et faisons le montage.",
   l2="Retour en 48 heures, prêt pour Instagram, TikTok et Shorts.",
   l3="Sans engagement : vous envoyez le clip, vous recevez le montage, vous décidez ensuite.",
   btn="Envoyer le clip par e-mail",
   subj="Clip brut - offre montage en 48 heures"),
 'hi': dict(
   h="एक कच्ची क्लिप भेजिए। 48 घंटे में पूरा एडिट वापस — पहला मुफ़्त।",
   l1="आपके फ़ोन से एक क्लिप। स्क्रिप्ट और कैप्शन हम लिखते हैं, एडिट भी हम करते हैं।",
   l2="48 घंटे में वापस, Instagram, TikTok और Shorts पर पोस्ट करने के लिए तैयार।",
   l3="कोई बाध्यता नहीं: क्लिप भेजिए, एडिट लीजिए, फ़ैसला बाद में।",
   btn="ईमेल पर क्लिप भेजिए",
   subj="कच्ची क्लिप - 48 घंटे का एडिट ऑफ़र"),
 'id': dict(
   h="Kirim satu klip mentah. Kami balas hasil edit lengkap dalam 48 jam — yang pertama gratis.",
   l1="Satu klip dari ponsel Anda. Kami yang menulis skrip dan takarir serta mengerjakan editannya.",
   l2="Kembali dalam 48 jam, siap diposting di Instagram, TikTok, dan Shorts.",
   l3="Tanpa kewajiban: kirim klipnya, terima hasil editnya, putuskan setelah itu.",
   btn="Kirim klip lewat email",
   subj="Klip mentah - penawaran edit 48 jam"),
 'it': dict(
   h="Invia una clip grezza. Ti restituiamo il montaggio completo in 48 ore — la prima è gratis.",
   l1="Una clip dal tuo telefono. Scriviamo noi il copione e i sottotitoli e facciamo il montaggio.",
   l2="Indietro in 48 ore, pronta per Instagram, TikTok e Shorts.",
   l3="Nessun impegno: invii la clip, ricevi il montaggio, decidi dopo.",
   btn="Invia la clip via email",
   subj="Clip grezza - offerta montaggio in 48 ore"),
 'ja': dict(
   h="素材クリップを1本送ってください。48時間で完成した編集をお返しします。1本目は無料です。",
   l1="スマホで撮ったクリップ1本で大丈夫です。台本と字幕はこちらで書き、編集も行います。",
   l2="48時間でお戻しし、Instagram・TikTok・Shortsにそのまま投稿できます。",
   l3="契約の必要はありません。クリップを送り、編集を受け取り、それから決めてください。",
   btn="メールでクリップを送る",
   subj="素材クリップ - 48時間編集のご提案"),
 'ko': dict(
   h="원본 클립 하나를 보내주세요. 48시간 안에 완성된 편집본을 보내드립니다. 첫 편집은 무료입니다.",
   l1="휴대폰으로 찍은 클립 하나면 됩니다. 대본과 자막은 저희가 쓰고 편집도 저희가 합니다.",
   l2="48시간 안에 돌려드리며, Instagram·TikTok·Shorts에 바로 올릴 수 있습니다.",
   l3="약정은 없습니다. 클립을 보내고 편집본을 받은 뒤에 결정하세요.",
   btn="이메일로 클립 보내기",
   subj="원본 클립 - 48시간 편집 제안"),
 'ms': dict(
   h="Hantar satu klip mentah. Kami pulangkan suntingan penuh dalam 48 jam — yang pertama percuma.",
   l1="Satu klip dari telefon anda. Kami tulis skrip dan sari kata serta buat suntingan.",
   l2="Kembali dalam 48 jam, sedia untuk dimuat naik di Instagram, TikTok dan Shorts.",
   l3="Tanpa komitmen: hantar klip, terima suntingan, putuskan selepas itu.",
   btn="Hantar klip melalui e-mel",
   subj="Klip mentah - tawaran suntingan 48 jam"),
 'nl': dict(
   h="Stuur één ruwe clip. Wij sturen de volledige montage binnen 48 uur terug — de eerste is gratis.",
   l1="Eén clip van je telefoon. Wij schrijven het script en de ondertitels en doen de montage.",
   l2="Binnen 48 uur terug, klaar voor Instagram, TikTok en Shorts.",
   l3="Zonder verplichting: je stuurt de clip, je krijgt de montage, daarna beslis je.",
   btn="Stuur de clip per e-mail",
   subj="Ruwe clip - montage binnen 48 uur"),
 'pl': dict(
   h="Wyślij jeden surowy klip. Zwrócimy gotowy montaż w 48 godzin — pierwszy jest gratis.",
   l1="Jeden klip z telefonu. Scenariusz i napisy piszemy my, montaż też robimy my.",
   l2="Wracamy w 48 godzin, gotowe do publikacji na Instagramie, TikToku i Shorts.",
   l3="Bez zobowiązań: wysyłasz klip, dostajesz montaż, decydujesz potem.",
   btn="Wyślij klip e-mailem",
   subj="Surowy klip - montaż w 48 godzin"),
 'pt': dict(
   h="Envie um clipe bruto. Devolvemos a edição completa em 48 horas — o primeiro é grátis.",
   l1="Um clipe do seu celular. Nós escrevemos o roteiro e as legendas e fazemos a edição.",
   l2="De volta em 48 horas, pronto para Instagram, TikTok e Shorts.",
   l3="Sem compromisso: você envia o clipe, recebe a edição e decide depois.",
   btn="Enviar o clipe por e-mail",
   subj="Clipe bruto - oferta de edição em 48 horas"),
 'ru': dict(
   h="Пришлите один исходный клип. Вернём готовый монтаж за 48 часов — первый бесплатно.",
   l1="Один клип с телефона. Сценарий и субтитры пишем мы, монтаж тоже делаем мы.",
   l2="Возвращаем за 48 часов, готово к публикации в Instagram, TikTok и Shorts.",
   l3="Без обязательств: присылаете клип, получаете монтаж, решаете потом.",
   btn="Прислать клип на почту",
   subj="Исходный клип - монтаж за 48 часов"),
 'tr': dict(
   h="Bir ham klip gönderin. Tam kurguyu 48 saat içinde geri gönderiyoruz — ilki ücretsiz.",
   l1="Telefonunuzdan bir klip yeter. Senaryoyu ve altyazıları biz yazıyor, kurguyu biz yapıyoruz.",
   l2="48 saat içinde geri dönüyor, Instagram, TikTok ve Shorts için hazır.",
   l3="Taahhüt yok: klibi gönderin, kurguyu alın, sonra karar verin.",
   btn="Klibi e-postayla gönder",
   subj="Ham klip - 48 saatte kurgu teklifi"),
 'zh': dict(
   h="发送一条原始素材，48 小时内返回完整剪辑——第一条免费。",
   l1="用手机拍一条素材即可。脚本和字幕由我们写，剪辑也由我们做。",
   l2="48 小时内返回，可直接发布到 Instagram、TikTok 和 Shorts。",
   l3="没有约束：发来素材，收到剪辑，之后再决定。",
   btn="通过邮件发送素材",
   subj="原始素材 - 48 小时剪辑"),
}

MAIL = "tarekalzoghby21@gmail.com"

def block(t):
    href = "mailto:%s?subject=%s" % (MAIL, urllib.parse.quote(t['subj']))
    return (
      '\n<div class="free-offer" style="max-width:640px;margin:18px auto 8px;background:#FFFDF8;color:#1A1A1A;'
      'border:2px solid #E8C65A;border-radius:16px;padding:16px 18px;text-align:start;'
      'box-shadow:0 8px 22px rgba(0,0,0,.22);direction:inherit">\n'
      ' <p style="margin:0 0 10px;font-size:1.05rem;font-weight:800;color:#0F3D2E;line-height:1.55">%s</p>\n'
      ' <ul style="margin:0 0 12px;padding-inline-start:20px;font-size:.95rem;line-height:1.75">\n'
      '  <li>%s</li>\n  <li>%s</li>\n  <li>%s</li>\n </ul>\n'
      ' <a href="%s" style="display:inline-block;text-decoration:none;background:#0F3D2E;color:#FFFDF8;'
      'font-weight:800;padding:12px 20px;border-radius:12px;font-size:16px">%s</a>\n</div>\n'
    ) % (t['h'], t['l1'], t['l2'], t['l3'], href, t['btn'])

pages = [('index.html', 'ar'), ('ar/index.html', 'ar')] + [('%s/index.html' % k, k) for k in T if k != 'ar']

done = []
for path, lang in pages:
    s = open(path, encoding='utf-8').read()
    if 'class="free-offer"' in s:
        print('already:', path); continue
    i = s.index('</h1>')
    if s.count('</h1>') != 1:
        print('WARN multiple h1:', path, s.count('</h1>'))
    s = s[:i+5] + block(T[lang]) + s[i+5:]
    open(path, 'w', encoding='utf-8').write(s)
    done.append((path, lang, s.count('class="free-offer"')))

print('inserted:', len(done))
for d in done: print(' ', d[0], d[1])
