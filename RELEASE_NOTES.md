# Automatic releases

## 3.0.35 — Denetim süreleri rapora eklendi

`tools.RunChecks`, alt süreci başlatma ve sonucunu bekleme süresini `results.json` dosyasındaki `seconds` alanına yazıyor ve konsolda gösteriyor. Ölçüm sistem saati değişikliklerinden etkilenmeyen bir sayaç kullanıyor.

Base commit: `70c9f4192e1aebb8beb99bbb6b7d6639e7297880`. Local tag: `auto/v3.0.35`.

Limitations:

- Süreler bu çalıştırmada ölçülen bekleme süreleridir. Konsol ve dosyaya rapor yazma süreleri ölçüme dahil değildir.
- Windows, paket doğrulayıcısı ve test dosyası için yazma erişimini reddetti. Paket özeti karşılaştırması açık kaldı ve paketli EXE testi çalıştırılmadı.

## 3.0.34 — Denetim raporu çıkış kodunu ve zaman aşımını kaydediyor

`tools.RunChecks`, `results.json` dosyasında her denetim için `returncode` ve `timed_out` alanlarını yazıyor. Alt süreç başlatılamadığında veya zaman aşımına uğradığında `returncode` değeri `null` oluyor. `timed_out` alanı bu iki durumu ayırt ediyor.

Base commit: `9be4f440663cd97b60b0a27cbf03948978af776d`. Local tag: `auto/v3.0.34`.

Limitations:

- Windows, `tools/VerifyDesktopPackage.py` ve `tests/test_packaged_reporting.py` dosyalarına yazma erişimini reddetti. Paket özeti denetimi bu döngüde uygulanamadı.

## 3.0.33 — Zaman aşımında test çıktıları korunuyor

`tools.RunChecks`, zaman aşımına uğrayan alt sürecin standart çıktı ve hata akışlarını ayrı başlıklarla günlüğe yazıyor. Yarım kalan UTF-8 karakterleri `�` ile gösteriliyor. Zaman aşımı denetimi başarısız sayılıyor ve komut çıkış kodu 1 döndürüyor.

Base commit: `98486a45b29354429600b5b15b78edc49eaccc94`. Local tag: `auto/v3.0.33`.

Limitations:

- Paket özeti yaması bu döngüde de uygulanamadı. Windows, `tools/VerifyDesktopPackage.py` ve `tests/test_packaged_reporting.py` için yazma erişimini reddetti.

## 3.0.32 — Node.js yolu bulunamadığında denetim raporu kaydediliyor

`tools.RunChecks`, Node.js yürütülebilir dosyasının yolunu belirleyemediğinde her JavaScript denetimini gerekçesiyle başarısız olarak kaydediyor. Python ve C++ denetimlerine devam ediyor, `results.json` dosyasını yazıyor ve 1 çıkış kodu döndürüyor.

Base commit: `af04647189f2816931b00c57a7cd1e1d9b13dc7e`. Local tag: `auto/v3.0.32`.

Limitations:

- Boş `summary.json` dosyasının mevcut paket doğrulayıcı tarafından kabul edildiği yeniden üretildi. `tools/VerifyDesktopPackage.py` dosyasına yazma girişimi reddedildi. Paket özeti doğrulaması bekliyor ve paketli EXE bu döngüde çalıştırılmadı.

## 3.0.31 — Başlatılamayan proje denetimleri raporlanıyor

`tools.RunChecks`, bir alt süreç başlatılamadığında hatayı ilgili denetim günlüğüne yazıyor, kalan denetimlere devam ediyor ve sonuç raporunu kaydederek 1 çıkış kodu döndürüyor.

Base commit: `4a19e33418eca59eee12e1431ed59edb1b0f4579`. Local tag: `auto/v3.0.31`.

Limitations:

- Düzeltme, alt süreç başlatılırken oluşan işletim sistemi hatalarını kapsıyor. Node.js yolu belirlenirken oluşan hata bu kapsamın dışında.
- `tools/VerifyDesktopPackage.py` dosyasına yazma erişimi yine reddedildi. Paket özeti doğrulaması bekliyor ve paketli EXE bu döngüde çalıştırılmadı.

## 3.0.30 — Paketli EXE raporlarında denklem kataloğu metin denetimi

`tools.VerifyDesktopPackage`, dışa aktarılan iki denklem kataloğunun tam metnini çalışma ağacındaki karşılıklarıyla karşılaştırıyor. Karşılaştırma yerel kaynak bağlantılarını rapor klasörüne göre uyarlıyor ve satır sonlarını eşitliyor. Denetim README’de belgelendi.

Base commit: `7966a2cd6a181ea861403777dc4108dedbb47a6c`. Local tag: `auto/v3.0.30`.

Limitations:

- Paket doğrulaması mevcut CPU EXE’sinin başsız çalıştırmasını kapsadı. GPU paketi ve masaüstü arayüzü sınanmadı.

## 3.0.29 — Paketli EXE çıktısında zaman serisi doğrulaması

`tools.VerifyDesktopPackage` artık `history.csv` dosyasının sütun başlıklarını, örnek sayısını, satır sırasını ve hücre değerlerini `result.json` içindeki zaman serisiyle karşılaştırıyor. Denetim README’de belgelendi.

Base commit: `6244f6857dd2ec12f46161966267850180a1fd10`. Local tag: `auto/v3.0.29`.

Limitations:

- Paket doğrulaması mevcut CPU EXE’sinin başsız çalıştırmasını kapsadı. GPU paketi ve masaüstü arayüzü sınanmadı.

## 3.0.28 — Paketli EXE için başsız rapor doğrulaması

Önceki döngüde elle yapılan paket denetimi, README’de belgelenen isteğe bağlı `tools.VerifyDesktopPackage` komutuna dönüştürüldü. Komut, EXE ile başsız bir C++ hesabı çalıştırıyor ve her denetimin çıktılarını ayrı bir `.autodev` klasöründe saklıyor.

Base commit: `927be8a5999515a0bd19ea629b5296f082302f0a`. Local tag: `auto/v3.0.28`.

Limitations:

- EXE doğrulaması CPU paketinin başsız C++ rapor aktarımını kapsadı. GPU paketi ve masaüstü arayüzü bu döngüde sınanmadı.

## 3.0.27 — Masaüstü EXE’si için ayrı doğrulama hedefi

tools.BuildDesktop komutuna --dist-dir seçeneği eklendi ve kullanımı README’de belgelendi. Doğrulama EXE’si bu seçenekle .autodev altında üretildi.

Base commit: `39e73bf9477bf9052f34e081d12ec707c90a5408`. Local tag: `auto/v3.0.27`.

Limitations:

- Gerçek EXE doğrulaması CPU paketinin başsız rapor dışa aktarımını kapsadı. GPU paketi ve masaüstü arayüzü bu döngüde sınanmadı.
- İlk derleme çağrısı PowerShell günlük yönlendirmesiyle çıkış kodu 1 bildirdi. Üretilen EXE başarıyla çalıştı ve derleme komutu Python üzerinden tekrarlandığında çıkış kodu 0 döndü.

## 3.0.26 — Paketli C++ raporunun denklem ekleri için regresyon testi

Yeni test, paket kaynak düzenini proje içinde taklit ederek C++ koşu raporundan ana denklem kataloğuna, V11 kataloğuna ve iki katalogdaki kaynak dosyalarına giden bağlantıları doğruluyor. Dışa aktarılan kaynak kopyalarını asıllarıyla bayt düzeyinde karşılaştırıyor.

Base commit: `6cf4b7e15921bfee68d230a86a0f75b821ea5060`. Local tag: `auto/v3.0.26`.

Limitations:

- Mevcut test dosyasına yazma erişimi reddedildiği için regresyon ayrı bir test modülüne eklendi.
- Test PyInstaller kaynak düzenini geçici dosyalarla taklit ediyor. Paketli EXE bu döngüde derlenip çalıştırılmadı.

## 3.0.25 — Koşu raporlarındaki denklem dosyalarını belgele

README artık C++ raporlarında EQUATIONS.md üzerinden V11 kataloğuna nasıl ulaşıldığını, JavaScript raporlarında V11 kataloğunun hangi adla kaydedildiğini ve kaynak kopyalarının nerede bulunduğunu açıklıyor.

Base commit: `29384e78db31ceec7df9bdc7eea6b02b7cfe0bc7`. Local tag: `auto/v3.0.25`.

Limitations:

- Test dosyasına yazma erişimi reddedildiği için bağlantı doğrulaması tek seferlik çalıştırıldı.
- PowerShell etkinleştirme betiğini engelledi. Kontroller proje içindeki Python çalıştırıcısıyla doğrudan yürütüldü.
- Paketli masaüstü EXE bu döngüde çalıştırılmadı.

## 3.0.24 — C++ koşu raporundaki V11 denklem bağlantısını onar

C++ koşu dışa aktarımı, ana denklem kataloğunun bağlantı verdiği V11 kataloğunu ve kataloğun başvurduğu sekiz kaynak dosyasını rapor klasörüne ekliyor. C++ ve JavaScript dışa aktarımları aynı V11 ekleme kodunu kullanıyor.

Base commit: `a0231abeddf02e85522a1bb49c204e3f4b6cf07c`. Local tag: `auto/v3.0.24`.

Limitations:

- Paketli kaynak erişimi benzetildi. Yeni bir masaüstü EXE üretilip çalıştırılmadı.
- Test dosyasına yazma erişimi reddedildiği için yeni bağlantı kontrolü tek seferlik bir doğrulama olarak çalıştırıldı.

## 3.0.23 — V11 denklem raporunun kaynak bağlantılarını çevrimdışı çalışır hale getir

V11 dışa aktarımı, denklem kataloğunun başvurduğu Python ve JavaScript kaynaklarını ve araştırma notlarını rapor klasörüne kopyalıyor. Markdown koşu raporu, ekteki denklem kataloğuna doğrudan bağlantı veriyor.

Base commit: `b146135f6a2a22d614c87a8d45a6f74dd23e9a38`. Local tag: `auto/v3.0.23`.

Limitations:

- Paketli kaynak erişimi testte benzetildi. Yeni bir masaüstü EXE paketi üretilip çalıştırılmadı.

## 3.0.22 — Modernize rotary melter panels and responsive navigation

Light panels, clearer input states, responsive navigation and consistent browser version title; native and desktop workflow checks pass.

Base commit: `37c9d718d1823f52bf6e9ccf34e9bd1d6328e64a`. Local tag: `auto/v3.0.22`.

## 3.0.21 — Analiz raporuna genel hata durumu eklendi

Markdown raporu, başarısız koşu içeren analizlerde sonuç tablosunun üstünde `FAILED` gösteriyor. İptal bildirildiğinde genel durum `CANCELLED` olarak kalıyor ve başarısız koşular tabloda ayrıca işaretleniyor.

Base commit: `e6b4046f497a64afe6c6816a247018ccb478c8d8`. Local tag: `auto/v3.0.21`.

Limitations:

- Genel hata durumu kontrollü rapor verileriyle doğrulandı. Masaüstü öz sınaması çalıştırılmadı.

## 3.0.20 — Analiz raporuna son çekirdek sıcaklığı ve ısı kaybı eklendi

Markdown analiz tablosu, CSV’de zaten bulunan son çekirdek sıcaklığını °C ve ısı kaybını kWh cinsinden gösteriyor. Eksik sayısal değerler uzun çizgiyle, sıfır değerleri 0 olarak gösteriliyor.

Base commit: `1bcd3af0e57e3ba62f03a74cfb19dab878c11f1a`. Local tag: `auto/v3.0.20`.

Limitations:

- Rapor değerleri kontrollü test verileriyle doğrulandı. Masaüstü öz sınaması çalıştırılmadı.

## 3.0.19 — `--require-gpu` için `--self-test` zorunlu

Başlatıcı, `--require-gpu` seçeneği tek başına veya başka bir işlemle verildiğinde işlem başlamadan açıklayıcı bir hata ve çıkış kodu 2 döndürüyor. `--self-test` ile birlikte kullanıldığında seçenek masaüstü öz sınamasına iletiliyor. Kullanım kuralı README’ye eklendi.

Base commit: `a9c9a14e1ba43d863dc737be539fade48785e40f`. Local tag: `auto/v3.0.19`.

Limitations:

- Masaüstü çağrısı testte taklit edildi. WebView2 öz sınaması ve NVIDIA alan denetimi çalıştırılmadı.
- PowerShell yürütme politikası `AKTIF_ET.ps1` betiğini engelledi. Kontroller proje sanal ortamındaki Python çalıştırılabilir dosyasıyla doğrudan yürütüldü.

## 3.0.18 — Koşu iptali analiz manifestine yansıtılıyor

Motor analizin tamamı veya herhangi bir koşu için iptal bildirdiğinde Markdown raporu genel durumu `CANCELLED` olarak gösteriyor ve manifestte `cancelled: true` yazılıyor. Hem hata hem iptal bildiren koşular tabloda `FAILED` olarak gösterilmeye devam ediyor.

Base commit: `9320e61765db3e3f42e9fe37f149b6b92745d848`. Local tag: `auto/v3.0.18`.

Limitations:

- Kontroller başsız yürütüldü. WebView2 masaüstü testi çalıştırılmadı.
- PowerShell yürütme politikası `AKTIF_ET.ps1` betiğini engelledi. Kontrollerde proje sanal ortamının Python çalıştırılabilir dosyası doğrudan kullanıldı.

## 3.0.17 — Güç boyutlandırmasında iptal doğru raporlanıyor

C++ motoru, üst güç sınırındaki çözüm iptal edildiğinde veya arama ara adımlarda durdurulduğunda `cancelled: true` döndürüyor. İptal edilen arama için güç tahmini ya da hedefe ulaşılamadı sonucu üretilmiyor. Denklem kataloğu yeni davranışı açıklıyor.

Base commit: `e43ced4988847d4e49dcbe974b3d3579018814a8`. Local tag: `auto/v3.0.17`.

Limitations:

- Kontroller başsız yürütüldü. Masaüstü WebView2 testi çalıştırılmadı.
- PowerShell yürütme politikası `AKTIF_ET.ps1` betiğini engelledi. Kontrollerde proje sanal ortamındaki çalıştırılabilir dosyalar doğrudan çağrıldı.

## 3.0.16 — JavaScript koşularında C++ seçenekleri reddediliyor

JavaScript referans koşusunda `--integrator`, `--threads` veya `--water-model` açıkça verilirse komut, senaryoyu okumadan ilgili seçeneği bildiriyor ve çıkış kodu 2 döndürüyor. JavaScript motoruyla analiz isteği de senaryo okunmadan reddediliyor. README yeni davranışı açıklıyor.

Base commit: `f5cfd81240e0bdb3fcbdcfb2bcbaec24d28a3f0e`. Local tag: `auto/v3.0.16`.

Limitations:

- Değişiklik komut satırı doğrulamasıyla sınırlıydı. Masaüstü entegrasyon testi çalıştırılmadı.
- PowerShell yürütme politikası `AKTIF_ET.ps1` betiğini engelledi. Kontroller proje sanal ortamındaki Python doğrudan çağrılarak yürütüldü.

## 3.0.15 — Çakışan komut satırı işlemleri reddediliyor

Altı ana komut satırı seçeneği aynı ayrıştırma kuralına bağlandı. Bir komutta birden fazla ana işlem seçildiğinde uygulama herhangi bir işleme başlamadan çakışan seçenekleri bildiriyor ve çıkış kodu 2 döndürüyor. README yeni davranışı açıklıyor.

Base commit: `cbe2ac06b493547ec491f24aeda6c116f29a8b05`. Local tag: `auto/v3.0.15`.

Limitations:

- Çalışma komut satırı ayrıştırmasıyla sınırlıydı. Masaüstü entegrasyon testi çalıştırılmadı.
- PowerShell yürütme politikası `AKTIF_ET.ps1` betiğini engelledi. Kontroller proje sanal ortamındaki Python doğrudan çağrılarak yürütüldü.

## 3.0.14 — Güç boyutlandırmasında iptal durumu doğru raporlanıyor

Motor analizi iptal edilmiş olarak döndürdüğünde komut satırı raporları kaydedip çıkış kodu 1 veriyor. Markdown raporu ve manifest iptali belirtiyor. Tamamlanmamış güç aramasının ham sonucu analysis.json dosyasında saklanıyor.

Base commit: `2908e2867e0f90a90608c27137dc6f6c7d079322`. Local tag: `auto/v3.0.14`.

Limitations:

- Düzeltme, motorun sonuç döndürdüğü iptal durumlarını kapsıyor. Komut satırı ve rapor regresyonlarında motor yanıtı taklit edildi, gerçek motorun iptal yanıtı ayrıca doğrulandı.
- PowerShell yürütme politikası AKTIF_ET.ps1 betiğini engelledi. Kontroller proje sanal ortamındaki Python doğrudan çağrılarak tamamlandı.

## 3.0.13 — Analiz raporlarında yakınsama bölümü düzeltildi

Markdown raporu, yakınsama tanılarını ve yorumunu yalnızca yakınsama analizinde gösteriyor. Toplu analiz ve devir taraması raporları koşu sonuçlarını göstermeye devam ediyor.

Base commit: `00821ae688c6a0cdf1260234bd0e2391d831c2fa`. Local tag: `auto/v3.0.13`.

Limitations:

- Değişiklik Markdown raporlamasıyla sınırlı. Yeni regresyon testi örnek analiz sonuçlarıyla çalıştı.
- PowerShell yürütme politikası AKTIF_ET.ps1 betiğini engelledi. Kontroller proje sanal ortamının Python yürütücüsü doğrudan çağrılarak tamamlandı.

## 3.0.12 — Duyarlılık raporunda elastisite tablosu

Markdown raporu, hedef süresi ve giriş enerjisi için boyutsuz elastisiteleri parametre bazında gösteriyor. Motor bir elastisite hesaplayamadığında rapor ilgili gerekçeyi açıklıyor.

Base commit: `aa9ac89512a6e8579b1b55b9eb7e3bb5d014aa0a`. Local tag: `auto/v3.0.12`.

Limitations:

- Değişiklik Markdown raporuyla sınırlı. Yeni test, C++ motorunun sonuç biçimini temsil eden örnek verilerle çalıştı.
- PowerShell yürütme politikası AKTIF_ET.ps1 dosyasını engelledi. Kontroller proje sanal ortamının Python yürütücüsü doğrudan çağrılarak tamamlandı.

## 3.0.11 — Güç boyutlandırma raporu arama sonucunu açıklıyor

Markdown raporu, hedefe ulaşılabildiğinde koşullu güç tahminini kW cinsinden gösteriyor. Hedefe ulaşılamadığında aramanın güç üst sınırını ve C++ motorunun bildirdiği gerekçeyi gösteriyor. Boyutlandırma raporundan boş koşu tablosu ve yakınsama bölümü çıkarıldı.

Base commit: `d244b38c5755252c8a42c9ac546028120a560cbb`. Local tag: `auto/v3.0.11`.

Limitations:

- Değişiklik Markdown raporlamasıyla sınırlı. Regresyon testi, C++ motorunun sonuç biçimini temsil eden örnek verilerle çalıştı.

## 3.0.10 — Yeniden kullanılan klasörde eski zaman serisi temizleniyor

Tek hesap dışa aktarımında yeni sonuç zaman serisi içermiyorsa, aynı klasördeki önceki history.csv içeriği temizleniyor. Davranış README’ye ve ardışık dışa aktarımları sınayan regresyon testine eklendi.

Base commit: `e350eafd15a8a716a0d9033b690ea7eeca6fedd3`. Local tag: `auto/v3.0.10`.

Limitations:

- Boş zaman serisinde mevcut history.csv dosyası silinmez; içeriği boşaltılır.
- Masaüstü paketi yeniden üretilmedi.

## 3.0.9 — Boş analizlerde eski CSV satırlarının kalması düzeltildi

Analiz CSV’si artık her dışa aktarımda yeniden yazılıyor. Koşusuz analizlerde yalnızca sütun başlıkları kalıyor. Klasörün yeniden kullanımını doğrulayan regresyon testi ve README açıklaması eklendi.

Base commit: `00d3a00a49a5bf50508c009a24af9351a7123269`. Local tag: `auto/v3.0.9`.

Limitations:

- Hesap modelleri ve kayıt biçimleri değiştirilmedi.
- Masaüstü EXE paketi yeniden üretilmedi.

## 3.0.8 — Denklem eki hesap motoruyla eşleştirildi

JavaScript referans koşularına artık V11 denklem kataloğu ekleniyor. C++ koşuları kendi kataloğunu ve kaynak kopyasını koruyor. Masaüstü paketine V11 kataloğu eklendi; README güncellendi.

Base commit: `60574ac24b8ebbac5b6ec05c84d01d39e9955c0c`. Local tag: `auto/v3.0.8`.

Limitations:

- Hesap modelleri ve kayıt biçimleri değiştirilmedi.
- Masaüstü EXE paketi yeniden üretilmedi; önceki raporlar güncellenmedi.

## 3.0.7 — Markdown raporunda hesap motoru açıklaması düzeltildi

Tek hesap raporu artık kullanılan motoru belirtir. JavaScript referans sonuçlarında yanlış Eigen/Boost.Odeint açıklamaları yerine V11 yöntem açıklaması ve ilgili denklem belgesi gösterilir. README ve regresyon testi güncellendi.

Base commit: `d6497dd9c9ea8efe564960c885ad1faed6b63d71`. Local tag: `auto/v3.0.7`.

Limitations:

- Hesap modelleri ve kayıt biçimleri değiştirilmedi.
- Önceden üretilmiş raporlar güncellenmedi.

## 3.0.6 — Analiz raporlarının SHA-256 doğrulaması düzeltildi

Windows satır sonlarından kaynaklanan hash uyuşmazlığı yeniden üretildi ve giderildi. Manifest ve Markdown raporu artık analysis.json dosyasının gerçek baytlarını doğruluyor. Regresyon testi ve README güncellendi.

Base commit: `2d86aa050c7f2681b799d21cbe67ae76b0ea1ab1`. Local tag: `auto/v3.0.6`.

Limitations:

- Hesap modelleri ve kayıt biçimleri değiştirilmedi.
- Önceden üretilmiş raporlar güncellenmedi.

## 3.0.5 — Boş zaman serisinde hatalı CSV bağlantısı düzeltildi

HTML raporu artık yalnızca zaman serisi örnekleri varsa CSV bağlantısı gösteriyor; örnek yoksa açık bir açıklama sunuyor. Regresyon testi ve README güncellendi.

Base commit: `cf703fcbf87e8ee0d2f0efcaee20eb7da86fe709`. Local tag: `auto/v3.0.5`.

Limitations:

- Hesap modelleri ve kayıt biçimleri değiştirilmedi.
- HTML içeriği otomatik testle doğrulandı; tarayıcıda görsel inceleme yapılmadı.

## 3.0.4 — HTML hesap raporuna açık iptal durumu eklendi

HTML raporu artık CANCELLED/COMPLETED durumunu ve iptal edilen koşuların kısmi sonuç açıklamasını gösteriyor. Regresyon testi ve README güncellendi; sonuç veri biçimi korundu.

Base commit: `30b3ed58ac1f95296a029afe3f21b566c1a871cb`. Local tag: `auto/v3.0.4`.

Limitations:

- Hesap modelleri değiştirilmedi.
- HTML içeriği otomatik testle doğrulandı; tarayıcıda görsel inceleme yapılmadı.

## 3.0.3 — Tek hesap raporlarında iptal durumu görünür hale getirildi

Markdown raporuna CANCELLED/COMPLETED durumu ve iptal edilen koşular için kısmi sonuç açıklaması eklendi. Koşu manifestine cancelled alanı eklendi. Sonuç JSON'u korundu; regresyon testi ve README güncellendi.

Base commit: `1dd2014b9f461afa11cbe7e24c43207c2cb4d73c`. Local tag: `auto/v3.0.3`.

Limitations:

- Hesap modelleri değiştirilmedi.
- Masaüstü görsel testi çalıştırılmadı; değişiklik Markdown ve JSON manifestiyle sınırlı.

## 3.0.2 — Analiz raporlarında iptal durumunun görünürlüğü düzeltildi

İptal edilen analiz koşuları Markdown raporunda CANCELLED olarak gösteriliyor ve kısmi sonuç açıklaması ekleniyor. CSV çıktısına cancelled sütunu eklendi. Hata bilgileri ve JSON biçimi korundu; regresyon testi ve README güncellendi.

Base commit: `e00f47c601420b7ba7a5d0297f73db038cb51e12`. Local tag: `auto/v3.0.2`.

Limitations:

- Masaüstü görsel testi çalıştırılmadı; değişiklik Markdown ve CSV raporlamasıyla sınırlı.
- Hesap modelleri değiştirilmedi.

## 3.0.1 — İptal edilen tek hesap için çıkış kodu düzeltildi

--run, iptal edilmiş hesabın raporunu kaydettikten sonra artık çıkış kodu 1 döndürüyor. Tamamlanıp hedef sıcaklığa ulaşamayan hesaplar başarı kodunu koruyor. README ve regresyon testleri güncellendi.

Base commit: `e109de64a239591f98982e0bbad5a2a99ca19d92`. Local tag: `auto/v3.0.1`.

Limitations:

- İptal sonucu kontrollü test verisiyle doğrulandı; masaüstünde canlı iptal testi yapılmadı.

Included earlier upgrades:

- e109de6 auto: İptal edilen tek hesap için çıkış kodu düzeltildi
- 87c457f auto: Çelişkili hesap komutları engellendi
- 35ea625 auto: Başarısız analizler komut çıkış koduna yansıtıldı
- 475e3f7 auto: Analiz raporlarında başarısız koşular görünür hale getirildi
