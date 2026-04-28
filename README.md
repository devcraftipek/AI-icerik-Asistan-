**AI Content Assistant (AI İçerik Asistanı)**

AI İçerik Asistanı, kullanıcıların verdikleri metinleri analiz ederek en uygun SEO Anahtar Kelimelerini ve Sosyal Medya Hashtag'lerini saniyeler içinde oluşturan full-stack bir web uygulamasıdır.
Proje, modern bir API mimarisi (FastAPI) ile yapay zekanın (OpenAI) gücünü bir araya getirir.

**Özellikler**
1.SEO Analizi: Metnin içindeki en stratejik 5 anahtar kelimeyi tespit eder.

2.Hashtag Üretimi: Sosyal medya paylaşımları için etkileşimi artıracak 5 yaratıcı hashtag oluşturur.

3.Yapay Zeka Destekli: Arka planda gpt-4o-mini modeli ile yüksek doğrulukta analiz yapar.

4.Modern Arayüz: Tailwind CSS ile tasarlanmış, duyarlı (responsive) ve şık kullanıcı deneyimi.

5.Hızlı ve Verimli: Asenkron yapısı sayesinde hızlı yanıt süresi ve akıcı animasyonlar.

**Teknoloji Yığını (Tech Stack)**
**Backend**
-Python 3.x
-FastAPI: Yüksek performanslı API framework'ü.
-OpenAI API: Doğal dil işleme (NLP) işlemleri için.
-Pydantic: Veri doğrulama ve yönetimi.
-CORS Middleware: Farklı kökenlerden gelen istekleri yönetmek için.

**Frontend**
-HTML5 & Vanilla JavaScript
-Tailwind CSS: Modern ve hızlı UI tasarımı.
-Google Fonts (Inter): Tipografi kalitesi için.

**Kurulum ve Çalıştırma**
1. Sanal Ortam Oluşturun ve Bağımlılıkları Yükleyin
python -m venv venv
source venv/bin/activate  # Windows için: venv\Scripts\activate
pip install fastapi uvicorn openai python-dotenv

2.Çevresel Değişkenleri Ayarlayın
Projenin ana dizininde bir .env dosyası oluşturun ve OpenAI API anahtarınızı ekleyin:
OPENAI_API_KEY=your_api_key_here

3.Backend'i Başlatın
uvicorn main:app --reload
API varsayılan olarak http://127.0.0.1:8000 adresinde çalışacaktır.

4.Frontend'i Açın
index.html dosyasını tarayıcınızda açarak uygulamayı kullanmaya başlayabilirsiniz.

├── main.py             FastAPI uygulama merkezi ve endpoint'ler
├── extractor.py        OpenAI entegrasyonu ve analiz mantığı
├── index.html          Frontend arayüzü ve JavaScript mantığı
├── .env                API anahtarı (Git'e eklenmemeli!)

**Kullanım Notları**
Analiz yapılacak metnin en az 10 karakter uzunluğunda olması gerekir.
Uygulama, yapay zekadan gelen yanıtları yapılandırılmış JSON formatında işleyerek hata payını minimize eder.

<img width="1146" height="562" alt="1" src="https://github.com/user-attachments/assets/65f6b42b-277a-456d-892a-0ee624aff9c1" />
<img width="2650" height="1494" alt="Gemini_Generated_Image_i41jogi41jogi41j" src="https://github.com/user-attachments/assets/0a079f30-daca-4b87-96b4-589dfd8b01f8" />


