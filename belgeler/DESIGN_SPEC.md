# DESIGN_SPEC · kulaklik-standi · r4
Program: CATIA V5R20 (depoda program kartı yok; workflow.py bu programı tanımaz, kontroller elle yürütülür). Birim mm.
Eksen: X genişlik, +Y arkaya, Z yukarı, masa Z=0. Menteşe ekseni Y=0, Z=70 (r3). Dönme ekseni X=0,Y=0 (düşey). Beşik parçasının kendi ekseni: Z telefon boyunca yukarı, -Y ekrana doğru, orijin menteşe ekseni.
Vidasız: Taban, Kule (döner), Direk, Besik, Tutucu (2 adet aynı parça). Besik kaldırılıp çevrilip bırakılır; tabandaki sabit diş (kama) besik silindirindeki 5 oluktan birine girer.
| id | özellik | hedef | tolerans |
|---|---|---|---|
| D1 | Taban dış ölçü X,Y | 140 x 212 (Y -38..174) | ±0.1 |
| D2 | Taban plaka kalınlığı | 8 | ±0.1 |
| D3 | Kutu yuvası (kutu 57.8x51.7x26.5) | 59.4 x 53.3, taban Z=3 | ±0.1 |
| D4 | Askı oturma tepesi Z | 230 | ±0.5 |
| D5 | Askı dudaklar arası açıklık (Y) düz / üst | 42 / 54 | ±0.2 |
| D6 | Telefon yuvası derinliği (sırt-dudak) | 15 | ±0.1 |
| D7 | Tepsi kablo açıklığı | 32 x 15 | ±0.1 |
| D8 | Açı kademeleri (yataydan) | 36,48,60,72,84° | ±0.1° |
| D9 | Silindir R / yatak R | 24.0 / 24.3 | ±0.05 |
| D10 | Diş genişliği / oluk genişliği | 2.0 / 2.6 | ±0.05 |
| D11 | Direk geçmesi yüzey boşluğu | 0.15 | ±0.05 |
| V0 | Her parça 1 geçerli katı | 1 | 0 |
| V1 | 5 açının hepsinde parçalar arası çakışma hacmi | 0 mm3 | <0.1 |
| V2 | Baskı kutusu 220x220x250 içinde | evet | |
| V3 | Montaj ağırlık merkezi, telefon ve kulaklıkla, 5 açıda taban izi içinde | kenara en az 20 | |
| V4 | 48-84° dik telefon (170x85x14) askıdaki kulaklığa (Y yarı derinlik 40) değmez | >0 | |
| D12 | Yatak arka duvar üstü Z (eksenin üstünde, diş atmasını önler) | 73 | ±0.1 |
| V5 | 36° kademede yatay telefon (170x85x14) direğe ve kulaklığa değmez | >0 | |
| V6 | 48-84° dik telefon direğe değmez | >0 | |
Not: 36° kademesi YALNIZ yatay telefon içindir; dik telefon 48, 60, 72, 84° kullanır.
Değişiklik r2: RV1-01 için 36° kapsamı daraltıldı (V5, V6), arka duvar 58 -> 63 (D12).
Kaynaklar: kutu https://www.qcy.com/products/qcy-t13-pro ; kulaklık 195*180*80 https://www.havitnepal.com/product/havit-h635bt-wireless-headphones/
(eski BT5.0 sürüm sayfası; kullanıcının BT 6.0 sürümünde ölçü ve bant genişliği doğrulanamadı). Telefon zarfı varsayımdır.
Baskı: knowledge/dfm-additive kartları (çıkıntı <=45°, köprü <=20, boşluk 0.1-0.5).
Baskı yönü: Taban alt yüzü; Direk ön yüzü (Y min) tablada yatık; Besik yan yüzü (X min) tablada.

## r3 ekleri
| id | özellik | hedef | tolerans |
|---|---|---|---|
| D13 | Kule dönüş kademeleri | 0, ±15, ±30, ±45° | ±0.1° |
| D14 | Taban pimi / kule deliği çapı | 24.0 / 24.4 | ±0.05 |
| D15 | Dönüş dişi / oluğu genişliği; diş yüksekliği / oluk derinliği | 3.4 / 4.0 ; 3.0 / 3.4 | ±0.05 |
| D16 | Tutucu iç yüzü X (kademeler) | ±32,35,38,41,44 (telefon 64-88 mm) | ±0.1 |
| D17 | Kablo yuvaları çap / ağız | 5.2 / 3.6 ve 3.8 / 2.6 | ±0.05 |
| D18 | Kablo yuvası, telefon altından uzaklık (60°, düşey) | 55-75 | |
| V7 | 7 dönüş x 5 eğimde parçalar arası çakışma; tutucular 5 kademede | 0 | <0.1 |
| V8 | Dönmüş telefon (yatay 36-84°, dik 48-84°) direk, bant (Y126-166, |X|<=80, Z>=105 yay) ve kupalara (Y106-186, |X| 48-90, Z45-135) değmez | >0 | |
| V9 | Her dönüşte kutu yukarı alınabilir (11 mm kalkınca yuvadan çıkar) | çakışma 0 | |
Yatay telefonda tutucular çıkarılır. Baskı yönü: Kule alt yüzü, Tutucu yan (Z) yüzü tablada. V3 dönüşler için de geçerli.
| V10 | Hafifletme: direk ve toplam katı hacmi r2'den az (r2: direk 280.3, toplam 983.5 cm3); direkte en ince kaburga | >=4 mm | |
| V11 | Tutucu 5 kademenin hepsinde rayda kilitli: +Y ve -Y yönünde 0.5 mm öteleme, ±Z 0.5 mm öteleme | çakışma >0 | |
Değişiklik r4: RV3-01 için plaka arkasına C ray (V11), sırt pencereleri kaldırıldı; RV3-02 için askı başı dış hattı düzeltildi.
