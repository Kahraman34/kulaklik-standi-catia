KARAR: REVISE (tur 1 / 3)

# REVIEW · kulaklik-standi · r1
- Program: CATIA V5R20 (program kartı yok, kapı elle yürütüldü); ölçüm build123d ile, STEP'ler yeniden alınarak
- Model: Taban.stp, Direk.stp, Besik.stp, Kulaklik_Standi.stp (HASH_r1.txt ile aynı)
- Şartname: DESIGN_SPEC.md r1 · Tarih: 2026-12-29 · Hazırlayan: design-reviewer

## Bulgu
| id | önem | ilgili | beklenen | ölçülen | sorumlu / tekrar testi |
|---|---|---|---|---|---|
| RV1-01 | büyük | İstek: dik formatta açı ayarı; DESIGN_SPEC "Not" | 36° kademesi kulaklık yokken dik telefon (170x85x14) için kullanılabilir | Telefon direğe 7995.5 mm3 giriyor. 14 mm kalın telefonda 149.5 mm boya kadar temiz, 150 mm'de çakışıyor. İnce 72x147x8 telefon 2.09 mm ile geçiyor. | Modelleyen ve şartname yazarı. 36° dik telefon-Direk kesişimi 0 olmalı |

Çözüm seçenekleri: (a) Direği arkaya almak: +17 mm'de çakışma 0, pay için yaklaşık +20 mm; taban aynı oranda uzar (tabla sınırı 220, taban şu an 214, bu yüzden kutu aralığı da sıkılmalı). (b) En yatık kademeyi değiştirmek: 43°'de hâlâ 4.2 mm3, 48°'de 0. (c) 36°'yi yalnız yatay telefon ve en çok 149 mm dik telefon için sınırlamak; kullanıcıya açıkça söylenmeli.

## Ölçümler
| id | ölçülen | sonuç |
|---|---|---|
| D1 | 140.00 x 214.00 | GEÇTİ |
| D2 | 8.00 | GEÇTİ |
| D3 | 59.40 x 53.30, Z=3.00 | GEÇTİ |
| D4 | 230.00 | GEÇTİ |
| D5 | 42.00 / 54.00 | GEÇTİ |
| D6 | 15.00 | GEÇTİ |
| D7 | 32.00 x 15.00 | GEÇTİ |
| D8 | 36.0, 48.0, 60.0, 72.0, 84.0 | GEÇTİ |
| D9 | 24.00 / 24.30 | GEÇTİ |
| D10 | 2.00 / 2.60 | GEÇTİ |
| D11 | 0.15 | GEÇTİ |
| V0 | 1 / 1 / 1 geçerli katı, montajda 3 | GEÇTİ |
| V1 | 5 açıda 0.0; STEP montajında 0.0 | GEÇTİ |
| V2 | 140x214x58, 70x62x230, 84x67x134 | GEÇTİ |
| V3 | KM Y 44.3..74.2, X 0; en yakın kenar 70 | GEÇTİ |
| V4 | en küçük 3.39 (48°) | GEÇTİ |

## Karşı test
- Kaldırıp çevirme: 3.3 mm kaldırınca 30-90° arasında çakışma 0. Doğru açıda düz kaldırma da serbest.
- Diş atması (sürtünmesiz el hesabı): yatak tepkisi 4.7°'nin altına düşerse beşik yataktan çıkabilir. Dokunma yokken en küçük 32.9°. Dik telefonun en üstüne 84°'de 5 N basınca 8.0°, 8 N'da 5.1°, 12 N'da 3.6°. Sürtünme hesaba katılmadı, gerçekte pay daha büyük.
- Açı oynaklığı: ±0.6° serbest, ±0.8°'de temas.
- Kablo: 13x7x35 fiş gövdesi ve arkasındaki 25 mm düz kablo 5 açıda da 0 çakışma.
- Kutu: keskin köşeli kutu yuva köşelerine 39.9 mm3 değiyor, köşe yarıçapı 2.5 mm olunca 0. Gerçek kutunun köşe yarıçapı ölçülmedi. Yukarı çıkış yolu açık.
- Kulaklık zarfı: tabanla çakışma 0, en yakın 27 mm (kulak yastığı bölgesi).
- Direk: konik geçme, 1.6 mm inince yüzeye oturuyor, dibe 3 mm var; boşluk kendiliğinden kapanıyor.
- Baskı: Direk'te 45° üstü sarkma yok. Besik'te tek köprü kablo açıklığında 15 mm; Taban'da 12 mm çaplı ayak cepleri. İkisi de 20 mm sınırının altında.
- Dayanım (kopma) hesaplanmadı: ÖLÇÜLEMEDİ, FEA yapılmadı.

Görseller: views/r1-izo.png, views/r1-kesit-x5-36derece-telefon.png, views/r1-kesit-y126.png, views/r1-kesit-z12.png

## Öneri (karara etkisi yok)
- Yatak yan duvarlarını yükseltmek (Z 58'den menteşe eksenine doğru) sert dokunuşta atma payını artırır.
- Dik telefonun 36°'deki durumunu V satırı olarak şartnameye eklemek.
- Yatay telefonda yan tuşlar tepsiye gelebilir; gerçek telefonla denenmeli.
- H635BT bant genişliği doğrulanmalı (askı düzlüğü 42 mm).
