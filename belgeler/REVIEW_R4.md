KARAR: APPROVED

# REVIEW · kulaklik-standi · r4
- Program: CATIA V5R20 (program kartı yok, kapı elle yürütüldü); ölçüm build123d ile, STEP'ler yeniden alınarak
- Model: Taban, Kule, Direk, Besik, Tutucu, Kulaklik_Standi .stp (HASH_r4.txt ile aynı; Taban ve Kule r3 ile aynı dosya)
- Şartname: DESIGN_SPEC.md r4 · Tarih: 2026-12-29 · Hazırlayan: design-reviewer

## Önceki bulgular
- RV3-01 kapandı: +Y 0.5 mm ötelemede çakışma 32/35/38/41/44'te 74.0 / 54.3 / 34.6 / 16.9 / 13.5 mm3 (r3'te 41 ve 44'te 0). Sol tutucu aynı.
- RV3-02 kapandı: askı dikmesi Z 186.5-219.5 arasında en ince 7.38 mm (r3'te Z 212'de 0.46). Kesit alanı Z 212.05'te 1300.2 mm2 (r3'te 69.8).

## Ölçümler
| id | ölçülen | sonuç |
|---|---|---|
| D1, D2, D3, D10, D12-D15, D17, D18 | Taban/Kule dosyaları değişmedi, r3 ölçümü geçerli | GEÇTİ |
| D4 | 230.00 | GEÇTİ |
| D5 | 42.00 / 54.00 | GEÇTİ |
| D6 | 15.00 | GEÇTİ |
| D7 | 32 x 15 | GEÇTİ |
| D8 | 36, 48, 60, 72, 84 | GEÇTİ |
| D9 | 24.0 / 24.3 | GEÇTİ |
| D11 | 0.15 | GEÇTİ |
| D16 | iç yüz 32, 35, 38, 41, 44; oluklar X ±2, 5, 8, 11, 14 | GEÇTİ |
| V0 | 5 parça da 1 geçerli katı, montajda 6 | GEÇTİ |
| V1, V7 | 0 | GEÇTİ |
| V2 | en büyük parça 140x212x37; direk 70x62x230 yatık | GEÇTİ |
| V3 | en yakın kenar 62.7 | GEÇTİ |
| V4 | 3.39 | GEÇTİ |
| V5 | kulaklık 43.25 | GEÇTİ |
| V6, V8 | direk en az 4.89 (dik 48°, dönüş 15), kulaklık en az 14.78 | GEÇTİ |
| V9 | 0 | GEÇTİ |
| V10 | direk 173.2, toplam 811.3 cm3; en ince kaburga 4.00 | GEÇTİ (sınırda) |
| V11 | 5 kademede ±Y, ±Z en az 13.5 mm3 | GEÇTİ |

## Karşı test
- Takma: tırnak hariç gövde raya yandan 5 kademe boyunca ve dışarıya kadar 0 çakışmayla kayıyor. Tırnak yol boyunca 0.4 mm esnemeli; esnemiş dil (0.42 yukarı) raya değmiyor.
- Esneme (kaba, E 2500 MPa): dil 2.2 mm, serbest boy 16-17.5 mm, 0.4 mm için yaklaşık 15 N, gerinim %0.5. Tırnak oluğa 0.4 giriyor; kolun raydaki 0.25 mm boşluğu en kötü durumda bunu 0.15'e indiriyor, yine de kilitli (1 mm yana ötelemede çakışma 0.5 mm3).
- Yan itme direnci (kaba, sürtünmesiz): boşluğun durumuna göre 10-28 N. Telefon ağırlığı 0.25 kg = 2.5 N. Yandan itme tırnağı oluğa bastırıyor.
- 44'te kolun rayda kalan boyu 29.5 mm. 32'de iki tutucu arası 1.0 mm, değmiyor.
- Ray: dudak kalınlığı 2.5, dudak bindirmesi 2.5, arkasındaki plaka 6.0 mm (olukta 5.3).
- Tutucular dönüşte kule, direk ve kulaklıktan en az 29 mm uzak.
- Baskı: Direk ve Tutucu'da 45° üstü yüzey yok; Besik'te yalnız 15 mm kablo açıklığı köprüsü. Ray X boyunca uzandığı için yan yatık baskıda desteksiz.
- STL: baski_3..5 boyutları STEP ile aynı, hacim farkı en çok %0.03; baski_1 ve 2 değişmeyen Taban ve Kule ile uyumlu.

Görseller: views/r4-izo-arka.png, views/r4-kesit-z78-tutucu44.png, views/r4-direk-on.png; değişmeyen bölgeler için views/r3-kesit-x-7.png

## Teslimde söylenmeli
- 36° yalnız yatay telefon için; yatayda tutucular çıkarılır.
- Dayanım FEA ile hesaplanmadı. H635BT bant genişliği doğrulanmadı.

## Öneri (karara etkisi yok)
- Önce tek Tutucu ve Besik basılıp kayma sıkılığı denenmeli; tırnak geçmesi yazıcı toleransına duyarlı.
