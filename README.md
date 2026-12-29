# Kulaklık standı: CATIA V5 + Claude Code

![Parçalar tek tek birleşiyor; kule dönüyor, beşik eğiliyor, tutucular kayıyor, sonra bitmiş stand çevresinde dönülüyor](gorseller/kapak.gif)

Kulak üstü kulaklığı asan, kulak içi kulaklık kutusuna yer veren, telefonu hem eğen hem sağa sola döndüren,
vidasız ve 3B yazıcıda basılabilir bir masa standı.
Modeli Claude CATIA V5'te kurdu.

**Tasarıma elle hiç müdahale etmedim, yalnız ne istediğimi söyledim.** İlk isteğimi yazdım, revizelerin hepsini sesli
verdim. Çizim, ölçü ve model dosyalarının tamamı Claude'un işi.

[Türkişi Engineering](https://github.com/TurkisiEngineering)'in "Sıfırdan Yapay Zekâ ile CAD" serisinin ilk iki videosunu izleyip
[turkisi-cad-agent](https://github.com/TurkisiEngineering/turkisi-cad-agent) deposuyla yaptığım bir öğrenme çalışması.
Yeni mezun bir uçak mühendisiyim, CATIA'da giriş seviyesindeyim. **Stand henüz basılmadı.**

## İlk isteğim

> "Fonksiyonel bir kulaklık standı olacak, bunu 3d yazıcıda da bastırabilmek istiyorum. Kulak üstü kulaklığımı taşıyacak,
> aynı zamanda da kulak içi kulaklığımın kutusu için bir park yeri barındıran, telefonum için şarj kablosunu rahatça
> takabileceğim, hem dik hem de yatay formatta açısını ayarlayabileceğim basit bir telefon standı da barındıran; kulaklık
> standı istiyorum. İşlemi tamamen sen yürüteceksin [...]"

Claude'un sorularından sonra şunu ekledim:

> "Yalnız telefon standı için devrilme, kayma falan olmaması için düzgün dişler eklemeyi unutma. Açı ayarı için harici bir
> şey istemiyorum tasarımın kendiliğinde serbestliği olan bir tasarım yapmaya çalış olmuyorsa kademeli yapabilirsin."

Cihazlar: Havit H635BT kulaklık, QCY T13 Pro kutusu, kılıfıyla 85 x 170 x 14 mm'ye kadar telefon.

## Claude ne yaptı?

1. İsteği ölçülebilir bir [şartnameye](belgeler/DESIGN_SPEC.md) çevirdi: ölçüler, toleranslar, geçmesi gereken kontroller.
2. Parçaları CATIA'da [Python betikleriyle](betikler/) kurdu. Model ekranda adım adım oluştu.
3. STEP dosyalarını ikinci bir araçta (build123d) yeniden ölçtü: çakışma, boşluk, hacim, baskı yönü.
4. Her sürümü ayrı oturumda çalışan bir inceleyici ajana verdi. Modelleyen kendi işini onaylamadı.

## İlk çıktı

![İlk teslim: sabit telefon yatağı, dolu direk](gorseller/ilk-cikti.png)

İlk istekten çıkan model bu (r2). Yapabildikleri:

- Kulak üstü kulaklığı asıyor, kulak içi kutusunu yuvasında tutuyor.
- Telefonu dik ve yatay taşıyor. Eğim beş kademe: 36, 48, 60, 72, 84° (36° yalnız yatay telefon için).
- Tepsideki dişler telefonun öne kaymasını zorlaştırıyor, kablo tepsideki açıklıktan geçiyor.
- Üç parça; vida ve yapıştırıcı yok.

Eksikleri: telefon sağa sola dönmüyordu, dik dururken onu yandan tutan bir şey yoktu, direk dolu ve ağırdı.

## Revize cümlem

Revizeleri yalnız sesli olarak verdim. Sözlerim yazıya döküldüğü gibi duruyor, `[...]` olan yerler kısaltıldı:

> "[...] telefonun sağa ve sola, yani yatay eksende hareketini kısıtlayacak bir dişli göremedim. Yani telefon kayıp sağdan soldan düşsün istemezdim."
>
> "Yapalım o zaman. Kaydırmaz tabanı önemsemeyelim. Onu iptal edelim. Telefonun yandan kaymaması için özellikle dikey pozisyondayken kaymaması için o dişleri telefon tutucuyu ekleyebilirsin. Hani biraz böyle daha onu sağlıklı bir şekilde tutabilecek bir şeyler ekle. Ve sağa sola dönebilen şekilde de ayarla. Çünkü ben kulaklık standını diyelim sağ çaprazıma masanın köşesine koyacağım. Telefon bana doğru bakacak bir açıda olsun isterim. Onu kesinlikle ekleyelim. [...] Telefon kablosunun işte atıyorum 6-7 santimden sonra bir oraya bir yuva yaparsın. Telefon kablosunu oraya sabitlersin. Yani daha düzgün dursun diye."
>
> "Filament maliyetini işte ya da ağırlığı azaltacak çıktılar yapabilirsen de iyi olur. [...] Kulaklığın uzun bir sütunu var ya ya da işte yerde koyduğumuz tablada tablayı çok değiştirmene gerek yok ama hani böyle e, yük dağılımını çok etkilemeyecek, sağlamlığını bozmayacak şekilde tasarım olarak da mesela ne bileyim işte biraz daha düz geometriler değil de biraz daha böyle güzel havalı durabilecek çıkartmalar yapabilirsin. [...] Telefon tutacağın alt tarafında da çıkartmalar yaparsın diye tahmin ediyorum. Hani şarj kablosu oradan geçip bir sabitlemeyle e, alt taraftan uzatılabilir diye düşünüyorum."

## Claude bunlardan ne anladı?

| Ne dedim? | Claude ne anladı? | Ne yaptı? |
|---|---|---|
| "Telefonun yandan kaymaması için" | Dik telefon iki yandan tutulmalı, telefon genişlikleri farklı | 64 ile 88 mm arası telefona 3 mm'lik kademelerle ayarlanan iki tutucu |
| "sağa sola dönebilen şekilde de ayarla" | Stand masanın sağ köşesinde duracak, ekran bana bakmalı | İki yöne 15, 30 ve 45° dönen kule |
| "6-7 santimden sonra bir oraya bir yuva" | Kablo telefonun biraz altında sabitlenmeli | Kulenin önünde, telefonun yaklaşık 6 cm altında iki kablo yuvası |
| "ağırlığı azaltacak çıktılar" | Asıl fazlalık direkte. Boşluk açılmalı ama yük yolu korunmalı | Üçgen kafesli direk ve askı başında pencere |
| "tablayı çok değiştirmene gerek yok" | Taban aynı kalsın | Dış ölçü neredeyse aynı kaldı |
| "şarj kablosu oradan geçip" | Kablo telefonun altından inip öne çıkmalı | Tepside kablo açıklığı, kulenin önünde kanal |
| "Kaydırmaz tabanı önemsemeyelim" | Bu istek iptal | Yapılmadı |

## Revize sonrası neler değişti?

![Solda önceki sürüm yalnız eğiliyor, sağda son sürüm hem dönüyor hem eğiliyor](gorseller/once-sonra.gif)

Parça parça:

| Dönen kule | Yan tutucular |
|---|---|
| ![Kule kaldırılıp çevriliyor ve bırakılıyor](gorseller/revize-kule.gif) | ![Tutucular raya giriyor ve telefona yanaşıyor](gorseller/revize-tutucu.gif) |
| **Hafifletilmiş direk** | **Kablo yuvası** |
| ![Dolu direk ile kafesli direk yan yana dönüyor](gorseller/revize-direk.gif) | ![Kablo telefonun altından inip yuvaya oturuyor](gorseller/revize-kablo.gif) |

| | Önce (r2) | Sonra (r4) |
|---|---|---|
| Sağa sola dönüş | Yok | 0, 15, 30, 45° (iki yöne) |
| Dik telefona yan destek | Yok | İki ayarlı tutucu |
| Kablo sabitleme | Boş kanal | İki kalınlık için iki yuva |
| Direk hacmi | 280 cm³ | 173 cm³ (%38 az) |
| Toplam hacim | 984 cm³ | 811 cm³ (%17,5 az, yeni parçalar dahil) |
| Basılacak parça | 3 | 6 (5 çeşit) |

![Solda tutucuların kaydığı ray, sağda kablo yuvaları](gorseller/ray-ve-kablo.png)

## İnceleyici neyi yakaladı?

Dört incelemenin ikisi `REVISE` (düzeltilmeli) ile bitti:

| Sürüm | Karar | Bulgu | Çözüm |
|---|---|---|---|
| [r1](belgeler/REVIEW_R1.md) | REVISE | 36° eğimde dik duran büyük telefon direğe giriyor | 36° yalnız yatay telefona ayrıldı |
| [r2](belgeler/REVIEW_R2.md) | APPROVED | | İlk teslim |
| [r3](belgeler/REVIEW_R3.md) | REVISE | Tutucular en geniş iki kademede yerinden çıkıyor | Beşiğin arkasına kilitli ray |
| | | Askı başının duvarı bir noktada 0,46 mm | Profil düzeltildi, en ince yer 7,38 mm |
| [r4](belgeler/REVIEW_R4.md) | APPROVED | | Son sürüm |

![Solda r3: askı başının iki yanı kopmak üzere. Sağda r4: düzeltilmiş hâli](gorseller/aski-hata-duzeltme.png)

r3, modelleyen ajanın kendi kontrollerinden geçmişti. İki hatayı da bağımsız inceleme buldu.
Bu çalışmadan bana kalan en önemli ders bu.

## Süre ve token

Claude Code oturum kayıtlarından okundu. Araçların kurulumu ve bu sayfanın hazırlanması dahil değil.

| | |
|---|---|
| Model | Claude Opus 5.6 |
| İlk mesajdan onaylı son sürüme | yaklaşık 54 dakika (benim yanıt sürelerim dahil) |
| Claude'un yazdığı | yaklaşık 186 bin token (modelleyen 116 bin, inceleyici 69 bin) |
| Önbelleğe yazılan bağlam | yaklaşık 0,7 milyon token |
| Önbellekten tekrar okunan bağlam | yaklaşık 16,2 milyon token |

## Basmak isterseniz

![Parçaların ayrılmış görünüşü](gorseller/parcalar.png)

- [stl/](stl/) içindeki dosyalar baskı yönündedir. Tutucudan 2 adet basılır. En az 220 x 220 mm tabla gerekir, destek gerekmez.
- Önce beşiği ve bir tutucuyu basıp rayda rahat kaydığını deneyin.
- Direk sokete bastırılır, kule pime geçer, beşik kuleye oturur, tutucular raya yandan girer.
- Açı değiştirmek için kuleyi ya da beşiği 4 mm kadar kaldırıp çevirin ve bırakın.
- Yatay telefonda tutucular çıkarılır. 36° yalnız yatay telefon içindir.

## Kullanın, değiştirin

Bu depodaki modelleri ve betikleri isteyen herkes izin almadan kullanabilir, değiştirebilir, basabilir ve paylaşabilir.

- **CATIA V5R20 veya üstü:** `catia/` içindeki parçaların özellik ağacı duruyor. Eskizler ve uzunluklar düzenlenebilir.
- **Başka CAD programları:** `step/` dosyaları açılıp üzerinde oynanabilir, ama özellik ağacı gelmez.
- **Betikler:** Ölçülerin çoğu [build.py](betikler/build.py) içinde.

Parçalar birbirine formülle bağlı değildir. Birbirine geçen bir ölçüyü (ör. pim, ray, soket) değiştirirseniz karşı parçayı da
değiştirip boşluğu yeniden ölçün. `stl/` dosyaları yalnız baskı içindir, değişiklikten sonra yeniden dışa aktarılmalıdır.

## Neyi kanıtlamıyor?

- Baskı yapılmadı. Geçme sıkılığı yazıcıya göre değişebilir.
- FEA yapılmadı. Kuvvet ve devrilme değerleri kaba el hesabıdır.
- H635BT'nin bant genişliği doğrulanamadı. Askı 42 mm'ye kadar düz oturur, üst açıklık 54 mm'dir.
- CATIA, turkisi-cad-agent'ın desteklediği programlar arasında değil. Deponun ilkeleri ve inceleyici rolü kullanıldı,
  otomatik teslim kapısı (`workflow.py`) çalıştırılmadı.
- Eskizler sabit koordinatlıdır, ölçü kısıtı içermez. Modeli değiştirmek için betikleri düzenlemek daha kolaydır.

## Dosyalar

| Klasör | İçerik |
|---|---|
| [catia/](catia/) | CATIA V5R20 parçaları ve montajı. `Kulaklik_Standi.CATProduct` stand, `Kullanim_Gosterimi.CATProduct` temsili cihazlarla |
| [step/](step/) | Diğer CAD programları için |
| [stl/](stl/) | Baskı için |
| [belgeler/](belgeler/) | Şartname ve dört inceleme raporu. Raporlarda adı geçen ara dosyalar burada yok |
| [betikler/](betikler/) | Modeli kuran betikler. Klasör yolları değiştirildi, bu hâliyle yeniden çalıştırılmadı |

Görseller ve animasyonlar STEP dosyalarından üretildi. Telefon, kutu, kulaklık ve kablo temsilidir, basılacak parçalara dahil değildir.
Animasyonlardaki hız ve hareket sırası sunum içindir.

## Son söz

GitHub'dan hiç anlamıyorum. Bu sayfayı da metinleri, görselleri ve animasyonlarıyla Claude hazırladı; ben ne istediğimi
söyledim, okudum ve düzelttirdim.

Serinin yalnız ilk iki videosunu izledim. Yapay zekâ ile CAD konusunda sıfır bilgiyle, kendi fikrimden yola çıkarak neler
yapılabildiğini görmek ve göstermek istedim. Çıkan sonucu da sizinle paylaşmak istedim.

Yorumlarınızı merak ediyorum:

- Siz olsanız tasarımda neyi değiştirirdiniz?
- Basmadan önce neyi kontrol etmemi önerirsiniz?
- Bu yolda ilerlemek isteyen birine sıradaki adım olarak ne tavsiye edersiniz?

Türkişi Engineering ekibine seri ve açık kaynak depoları için teşekkürler.
