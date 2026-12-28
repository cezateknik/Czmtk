# CezaMat'ik

CezaMat'ik, ceza süresi ve adli para cezası hesaplamalarını masaüstünde pratik biçimde yapmak için geliştirilen bir `PyQt5` uygulamasıdır.

Uygulama içinde:

- temel ceza hesaplama akışı
- oran bazlı indirim / artırım işlemleri
- dolandırıcılık adli para cezası hesaplama modülü
- yardımcı araçlar penceresi
  - hapsi güne çevirme
  - APC orantılama
  - yaş hesaplama

bulunur.

## Kurulum

Windows x64 için Python 3.11.9 ile test edilen kurulum aşağıdadır.
Qt 5.15.2 eklenti yollarında karakter sorunlarını önlemek için sanal ortamı
Türkçe karakter içermeyen bir yolda oluşturun. PowerShell'de proje klasöründe çalıştırın.

```powershell
python -m venv "$env:TEMP\cm135"
$python = "$env:TEMP\cm135\Scripts\python.exe"
& $python -m pip install -r requirements.txt
```

## Çalıştırma

```powershell
& $python main.py
```

## Tek EXE oluşturma

```powershell
& $python -m pip install pyinstaller==6.17.0 pyinstaller-hooks-contrib==2026.11
& $python -m PyInstaller CezaMatik.spec
```

Derleme, `dist` içinde tek başına çalışan `CezaMatik.exe` ve aynı derlemenin
`CezaMatik-source.zip` arşivini üretir. EXE içinden de **Yardım > Lisans >
Kaynak Kodu Kaydet** ile bu arşivi alabilirsiniz. Lisans metinleri aynı menüdedir.

Web dağıtımında EXE bağlantısının yanına aynı derlemenin ücretsiz kaynak ZIP'ini
ve [bileşen kaynaklarını](THIRD_PARTY.md) koyun. Örnek bağlantı başlığı
**CezaMat'ik 1.3.4 kaynak kodu (ZIP)**. İlgili kaynaklara erişimi sürdürün.

## Proje Yapısı

- `main.py`: uygulama giriş noktası
- `ui/`: arayüz bileşenleri ve dialog pencereleri
- `utils/`: hesaplama ve yardımcı işlevler
- `assets/`: görsel dosyalar

## Notlar

- Uygulama `PyQt5` ile geliştirilmiştir.
- Hesaplamalarda hukuk uygulamasına uygun sabit dönüşümler kullanılmaktadır.
- Bazı yardımcı araçlarda `1 yıl = 365 gün` ve `1 ay = 30 gün` kabulü esas alınır.

## Lisans ve Üçüncü Taraf Notları

© 2025 İshak KOCATEPE. CezaMat'ik, GNU Genel Kamu Lisansı sürüm 3
(`GPL-3.0-only`) kapsamında lisanslanmıştır. 
[Tam lisans metni](LICENSE) · [Üçüncü taraf bildirimleri ve kaynak kodları](THIRD_PARTY.md)
