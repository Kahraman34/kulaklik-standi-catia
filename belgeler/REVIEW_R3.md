KARAR: REVISE

# REVIEW · kulaklik-standi · r3 (yeni istek, ilk inceleme)
- Program: CATIA V5R20 (program kartı yok, kapı elle yürütüldü); ölçüm build123d ile, STEP'ler yeniden alınarak
- Model: Taban, Kule, Direk, Besik, Tutucu, Kulaklik_Standi .stp (HASH_r3.txt ile aynı)
- Şartname: DESIGN_SPEC.md r3 · Tarih: 2026-12-29 · Hazırlayan: design-reviewer

## Bulgular
| id | önem | ilgili | beklenen | ölçülen | düzeltme / tekrar testi |
|---|---|---|---|---|---|
| RV3-01 | kritik | İstek r3 (dik telefon yandan kaymasın), D16 | Tutucu 5 kademenin hepsinde beşikte tutunmalı | ±41 ve ±44'te tutunmuyor. Ön kolun plaka düz ön yüzüne (X 40.5'te bitiyor) bindirmesi 41'de -0.5, 44'te -3.5 mm. 41'de 0.7 mm geri çekilince yana, 44'te doğrudan arkaya esnemeden çıkıyor (çakışma 0). Beşik arkaya yatık olduğu için ağırlık da bu yönde çekiyor. 76 mm'den geniş her telefon bu iki kademeyi ister; şartnamedeki 85 mm telefon 44'ü ister. 32, 35, 38 tutunuyor (38'de bindirme 2.5 mm). | Modelleyen. Tutunma, telefonun önüne değil plakanın arkasına veya kenarına alınmalı (ör. arka yüzde kırlangıç ray). Test: 5 kademede +Y 0.5 mm ötelemede çakışma > 0 |
| RV3-02 | büyük | V10 (kaburga >= 4 mm) | Direkte en ince kaburga >= 4 | Askı penceresinin iki yan dikmesi Z 212'de 0.46 mm. Z 210.75-214 arası 4 mm altında. İki dikmenin toplam kesiti Z 212.05'te 69.8 mm2, Z 200'de 1135.9 mm2. Askı başı gövdeye iki ince boyunla bağlı; 0.4 nozulda yaklaşık tek çizgi. | Modelleyen. Pencere köşesini (R4) içeri al veya dıştaki R6 / Z 212 girintisini doldur. Test: Z 186-220 arası en ince dikme >= 4 |

## Ölçümler
| id | ölçülen | sonuç |
|---|---|---|
| D1 | 140 x 212 (Y -38..174) | GEÇTİ |
| D2 | 8.00 | GEÇTİ |
| D3 | 59.40 x 53.30, Z=3.00 | GEÇTİ |
| D4 | 230.00 | GEÇTİ |
| D5 | 42.00 / 54.00 | GEÇTİ |
| D6 | 15.00 | GEÇTİ |
| D7 | 32 x 15 | GEÇTİ |
| D8 | 36, 48, 60, 72, 84 | GEÇTİ |
| D9 | 24.0 / 24.3 | GEÇTİ |
| D10 | 2.0 / 2.6 | GEÇTİ |
| D11 | 0.15 | GEÇTİ |
| D12 | 73.0 | GEÇTİ |
| D13 | 0, ±15, ±30, ±45 | GEÇTİ |
| D14 | 24.0 / 24.4 | GEÇTİ |
| D15 | 3.4 / 4.0 ; 3.0 / 3.4 | GEÇTİ |
| D16 | iç yüz 32, 35, 38, 41, 44 | ölçü GEÇTİ, işlev RV3-01 |
| D17 | 5.2 / 3.6 ve 3.8 / 2.6 | GEÇTİ |
| D18 | 56.2 | GEÇTİ |
| V0 | 5 parça da 1 geçerli katı, montajda 6 | GEÇTİ |
| V1 | 0 | GEÇTİ |
| V2 | en büyük 140x212x37 ve 70x62x230 (direk yatık) | GEÇTİ |
| V3 | en yakın kenar 62.7 | GEÇTİ |
| V4 | 3.39 (48°) | GEÇTİ |
| V5 | direk 52.3, kulaklık 43.25 | GEÇTİ |
| V6 | 12.4 | GEÇTİ |
| V7 | 0 | GEÇTİ |
| V8 | en küçük 4.9 (dik 48°, dönüş 15/30, direk) | GEÇTİ |
| V9 | 0 | GEÇTİ |
| V10 | direk 161.6, toplam 792.2 cm3; en ince 0.46 mm | KALDI (RV3-02) |

## Karşı test
- V7 sıfır çakışmayı ölçer, tutunmayı ölçmez; RV3-01 bu yüzden tablodan geçiyor.
- Tutucu 38'de: arka kol 3.0 mm (görevdeki 2.7 değil), tırnak 0.70, yerindeyken oluğa 0.45 giriyor. Kolu 0.45 esnetmek kabaca 8 N (E 2500 MPa kabulüyle). Yandan itme tırnağı oluğa bastırıyor.
- Kule yatması: pim boşluğu 0.3°'de temassız, 0.5°'de temas. Dönüş dişi 3 mm, bu yatmada dişten çıkmıyor. Dönüş boşluğu 0.5°'de temassız, 1°'de temas. Çevirmek için 3.05 mm kaldırmak yetiyor.
- Devrilme (kaba, dolu PLA): 45° dönük, 84° dik telefonun üst kenarına yaklaşık 4 N basınca stand devrilme sınırına gelir; seyrek dolguda daha az. Normal dokunuş için yeterli, sert basış için değil.
- Kablo: 5.0 ve 3.6 mm kablo telefon altından yuvaya, alt odadan öne 0 çakışmayla geçiyor; çıkış kuleyle döndüğü için sıkışmıyor. Yuva 3.6 mm'den ince kabloyu (küçük yuva 2.6'dan ince) tutmaz.
- Kutu: 30° ve 45° dönüşte dümdüz yukarı 40 mm'de kuleye çarpıyor; 11 mm kaldırıp yana veya 12.4 mm geriye alınca yol açık.
- Kule yatağı altındaki en ince cidar 3.72 mm (pim deliği tavanı ile yatak arası).
- Direk kafesi: yan kaburga 6.0 (pahta 4.5), çapraz yaklaşık 4.0 mm. Askıya yandan 10 N'da kaba eğilme gerilmesi 0.7 MPa. Kafes yeterli, sorun yalnız Z 212.
- Baskı: 45° üstü destek isteyen yüzey yok; köprüler Kule delik tavanı 16, Besik kablo açıklığı 15, Taban ayak cebi 12 mm.
- baski_1..5 STL: hacim farkı en çok %0.03, boyutlar STEP ile aynı. RV3 düzeltmesinden sonra yenilenmeli.

Görseller: views/r3-izo.png, views/r3-direk-on.png, views/r3-kesit-z78-tutucu44.png, views/r3-kesit-x-7.png

## Öneri (karara etkisi yok)
- V satırı ekle: "her kademede tutucu 0.5 mm geri ötelemede çakışır".
- Seyrek dolgu yerine Taban'ı daha dolu basmak devrilme payını artırır.
- 36° dik telefon kısıtı teslimde yine açıkça söylenmeli.
