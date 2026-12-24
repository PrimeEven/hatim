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
- Kelime anlamları: Tarteel AI [Quranic Universal Library](https://qul.tarteel.ai/), [qul-turkish-wbw-translation](https://github.com/furkancemalcaliskan/qul-turkish-wbw-translation) düzeltmeleriyle. Yanlış karşılıklar bu depoda düzeltildi. Liste `qa/duzeltmeler.tsv` dosyasında.
- Dilbilgisi: [Quranic Arabic Corpus](https://corpus.quran.com/) 0.4, [mustafa0x/quran-morphology](https://github.com/mustafa0x/quran-morphology) üzerinden. Yalnızca denetimde kullanılır, depoda durmaz.
- Ses çözücü: opus-decoder (MIT)
- Yazı tipleri: Amiri Quran, Fraunces ve Figtree (SIL OFL). Amiri Quran dosyasına U+2060 için boş bir harf eklendi.

## Metin doğruluğu

- Arapça metin dört ayrı metinle harf ve hareke düzeyinde karşılaştırıldı. Kalan farklar yalnızca yazım biçimidir: secde ayetlerindeki üst çizgi, 52:37'deki küçük sin harfinin yeri, 2:72, 11:41 ve 17:7'nin kodlanışı.
- 6236 ayetin sesi, özgün kayıtlarla süre ve dalga biçimi olarak karşılaştırıldı.
- Okunuş yaklaşıktır, tecvidin yerini tutmaz.
- Kelime anlamları bir uzman tarafından onaylanmadı. Anlam için meale bakılmalı.

## Metin denetimi

`python3 qa/denetle.py` her değişiklikte GitHub üzerinde kendiliğinden çalışır. Bir sorun varsa denetim kırmızıya döner.

- Arapça metin, okunuş, mealler ve kelime anlamları `qa/kilit.json` içindeki özetlerle karşılaştırılır. Tek harf değişse fark edilir.
- Her kelime anlamı Arapça kelimenin dilbilgisiyle karşılaştırılır. Kişi, tekil ve çoğul, olumsuzluk, kök ve özel ad kuralları vardır.
- Kuralların işaret ettiği satırlar tek tek okundu, doğru bulunanlar `qa/bakildi.tsv` dosyasına yazıldı. Yeni bir şüpheli satır çıkarsa denetim durur.
- Yapılan her düzeltme `qa/duzeltmeler.tsv` dosyasındadır. Biri geri gelirse denetim durur.

Bir hata görüldüğünde önce `qa/acik.tsv` dosyasına yazılır. O satır orada durdukça denetim geçmez. `--uygula` düzeltmeyi metne işler, `--kilitle` yeni özeti yazar.

Kurallar her hatayı göremez. Denemede yeri değiştirilen iki komşu karşılığın Türkçede %87'si, İngilizcede %70'si yakalandı.
