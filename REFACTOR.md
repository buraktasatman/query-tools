# Refactoring Plan for Linter Compliance

Bu belge, `query-tools` projesinde 10/10 pylint ve tam flake8 uyumluluğunu sağlamak için yapılacak adımları numaralandırılmış check kutuları şeklinde içerir.

## 1. `base_server.py` İyileştirmeleri
1.1. [x] Satır uzunluğu ihlallerini (E501) gidermek için 79 karakteri aşan satırları böl veya uygun formatta yeniden düzenle.
1.2. [x] Gereksiz `pass` deyimlerini (W0107) kaldır.
1.3. [x] `Too many arguments` (R0913) ve `Too many positional arguments` (R0917) uyarıları için parametre gruplama veya refaktör uygula.

## 2. `config.py` İyileştirmeleri
2.1. [x] Kullanılmayan `os` import ifadesini (W0611 / F401) temizle.
2.2. [x] Uzun satırları (E501 / C0301) standartlara uygun hale getir.
2.3. [x] Fazla boşlukları ve trailing whitespace (W293 / C0303) hatalarını temizle.
2.4. [x] Genel `Exception` yakalama (W0718) durumunu spesifik hata yakalama ile değiştir veya uygun loglama ekle.

## 3. `server.py` İyileştirmeleri
3.1. [x] Eksik sınıf docstring'lerini (C0115) ekle.
3.2. [x] Uzun satırları (E501 / C0301) düzenle.
3.3. [x] Hata yönetiminde `raise ... from exc` (W0707) kuralına uyarak explicit re-raising uygula.

## 4. `tests/test_server.py` İyileştirmeleri
4.1. [x] Uzun satırları (E501) düzelt.
4.2. [x] Eksik fonksiyon/metot docstring'lerini (C0116) ekle.

## 5. Doğrulama (Validation)
5.1. [x] Flake8 kontrolünü çalıştır ve sıfır hata aldığını doğrula.
5.2. [x] Pylint kontrolünü çalıştır ve 10/10 skorunu doğrula.
5.3. [x] Pytest test suitini çalıştırarak tüm testlerin geçtiğini doğrula.
