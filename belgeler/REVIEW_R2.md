KARAR: APPROVED

# REVIEW · kulaklik-standi · r2 (tur 2)
- Program: CATIA V5R20 (program kartı yok, kapı elle yürütüldü); ölçüm build123d ile, STEP'ler yeniden alınarak
- Model: Taban.stp, Direk.stp, Besik.stp, Kulaklik_Standi.stp (HASH_r2.txt ile aynı)
- Şartname: DESIGN_SPEC.md r2 · Tarih: 2026-12-29 · Hazırlayan: design-reviewer

## Önceki bulgu
RV1-01 kapandı: çözüm geometri değil, kapsam değişikliği. 36° yalnız yatay telefona ayrıldı; yatay telefon direğe 52.25, kulaklık zarfına 43.25 mm uzak. Dik telefon 48-84°'de direğe en az 12.39 mm. İstek karşılanıyor: dik 4, yatay 5 kademe.
Koşul: 36°'de 170 mm dik telefonun direğe çarptığı teslimde kullanıcıya açıkça yazılmalı.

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
| D12 | 63.00 | GEÇTİ |
| V0 | 1 / 1 / 1 geçerli katı, montajda 3 | GEÇTİ |
| V1 | 5 açıda 0.0; STEP montajında 0.0 | GEÇTİ |
| V2 | 140x214x63, 70x62x230, 84x67x134 | GEÇTİ |
| V3 | KM Y 44.3..70.8, X 0; en yakın kenar 70 | GEÇTİ |
| V4 | en küçük 3.39 (48°) | GEÇTİ |
| V5 | direk 52.25, kulaklık 43.25 | GEÇTİ |
| V6 | en küçük 12.39 (48°) | GEÇTİ |

## Ölçüm farkı
r1'e göre yalnız V2 (Taban Z 58 -> 63) ve V3 üst sınırı (74.2 -> 70.8) değişti. V3 farkı, artık izinli olmayan 36° dik telefonun hesaptan çıkmasından.

## Karşı test
- Değişen bölge: r1/r2 fark katısı tek parça, 3131.8 mm3 eklenmiş, çıkan 0. Eklenen bölge Y 11..30, Z 55..63; başka yer değişmemiş.
- Arka duvar: cidar Z60.5'te 5.70, üst yuvarlatmada Z62.9'da 4.74 mm. Z60 üstü dik, kaldırmayı kilitlemiyor.
- Kaldırıp çevirme: 3.2 mm kaldırınca 33-90° taramasında (3° adım) çakışma 0; doğru açıda düz kaldırma serbest.
- 36°'de sırt desteği ile arka duvar arası 6.40 mm.
- Diş atması (sürtünmesiz el hesabı): r1'de tepki açısı 4.7° altında beşik çıkabiliyordu. Duvar artık menteşe ekseninin üstünde, bu sınır arka yönde kalktı. 84° dik telefonun üstüne 12 N'da 3.6°, 30 N'da 1.8°; ikisi de duvarın içinde. Duvar ve diş dayanımı hesaplanmadı.
- Baskı: yeni duvarda 45° üstü sarkma yok.

Görseller: views/r2-izo.png, views/r2-kesit-x0-36derece-yatay.png; değişmeyen bölgeler için views/r1-kesit-y126.png, views/r1-kesit-z12.png

## Teslim notu (geometri bulgusu değil)
- `Taban.stl` hâlâ r1 (Z 58.0). Teslim edilmemeli veya yenilenmeli. `baski_1_Taban.stl` r2 ile uyumlu (Z 63.0, hacim 456119.6; STEP 456100.2). `baski_2_Direk.stl` ve `baski_3_Besik.stl` de STEP hacimleriyle uyumlu.
- Dayanım ÖLÇÜLEMEDİ (FEA yok). H635BT bant genişliği doğrulanmadı.
