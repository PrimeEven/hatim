# Hatim

Kur'an-ı Kerim'i seçtiğin sürede baştan sona okuman için günlük ayet planı. Her ayeti Arapçası, Türkçe okunuşu, meali ve sesiyle gösterir. Okunan kelimeyi işaretler, istersen ayeti kelime kelime çalıştırır. Bir sayfada 1 ile 10 arası ayet gösterir.

İlerleme yalnızca kullanılan telefonda saklanır.

Arayüz, okunuş, kelime anlamları ve mealler Türkçe ve İngilizce. Dil ayarlardan değişir.

## Kaynaklar

- Arapça metin: Khaled Hosny, fawazahmed0/quran-api üzerinden. Tanzil 1.1, quran.com, QUL ve Kral Fehd (KFGQPC) metinleriyle karşılaştırılıp düzeltildi.
- Mealler: Diyanet İşleri Başkanlığı (eski meal) ve Türkiye Diyanet Vakfı, Damarcreative/QuranAPI üzerinden
- İngilizce mealler: Saheeh International ve Marmaduke Pickthall, Damarcreative/QuranAPI üzerinden
- Türkçe okunuş: Arapça harekelerden kuralla üretilen okunuşla eşitlendi
- İngilizce okunuş: Türkçe okunuştan, Arapça harflere göre bu depoda üretildi
- Kıraat: Mahmud Halil el-Husarî, QuranHub/quran-audio-hafs-husary üzerinden
- Kelime zamanları: [quran-align](https://github.com/cpfair/quran-align), Colin Fair (CC BY 4.0). Tekrar edilen yerler ve bölüm sınırları bu depoda düzenlendi.
- Kelime anlamları: Tarteel AI [Quranic Universal Library](https://qul.tarteel.ai/), [qul-turkish-wbw-translation](https://github.com/furkancemalcaliskan/qul-turkish-wbw-translation) düzeltmeleriyle. Yan kelimeye kaymış veya zamiri yanlış yazılmış karşılıklar bu depoda düzeltildi.
- Ses çözücü: opus-decoder (MIT)
- Yazı tipleri: Amiri Quran, Fraunces ve Figtree (SIL OFL). Amiri Quran dosyasına U+2060 için boş bir harf eklendi.

## Metin doğruluğu

- Arapça metin dört ayrı metinle harf ve hareke düzeyinde karşılaştırıldı. Kalan farklar yalnızca yazım biçimidir: secde ayetlerindeki üst çizgi, 52:37'deki küçük sin harfinin yeri, 2:72, 11:41 ve 17:7'nin kodlanışı.
- 6236 ayetin sesi, özgün kayıtlarla süre ve dalga biçimi olarak karşılaştırıldı.
- Okunuş yaklaşıktır, tecvidin yerini tutmaz.
- Kelime anlamları bir uzman tarafından onaylanmadı. Anlam için meale bakılmalı.
