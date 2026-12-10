# Query Tools MCP Server

Bu dizin, sorgulama amaçlı araçların (query tools) yer aldığı MCP server projesini içerir.

## Teknik Detaylar
- **Dil:** Python
- **Transport:** stdio
- **Amaç:** Veri sorgulama ve bilgi getirme odaklı tool'ların geliştirilmesi.

## Kurallar
- Geliştirilen tüm tool'lar MCP standartlarına uygun olmalıdır.
- Tip güvenliği için Python type hints kullanılmalıdır.
- Hata yönetimi standartlaştırılmalı ve anlamlı hata mesajları dönülmelidir.
- Geliştirme sırasında yapılan her işlem `PROGRESS.md` dosyasına kaydedilecektir. Bir sebeple kesinti olursa bu dosyadaki bilgi, işlemin kaldığı yerden devam edilmesine imkan verecektir.
