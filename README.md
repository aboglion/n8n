# 🚀 منصة الأتمتة والذكاء الاصطناعي المتكاملة

<div dir="rtl">

## 📋 نظرة عامة

منصة متكاملة لأتمتة العمليات وجلب المحتوى من الويب باستخدام FastAPI و n8n و Evolution API مع دعم كامل للبحث الذكي ومعالجة البيانات. النظام مصمم للعمل محلياً بشكل كامل مع دعم Docker لسهولة النشر والإدارة.

## ✨ المميزات الرئيسية

- 🔍 **جلب ومعالجة المحتوى**: استخراج محتوى المواقع الإلكترونية بشكل ذكي
- 🔎 **محرك بحث متقدم**: محرك SearxNG للبحث الخاص والآمن
- ⚡ **أتمتة سير العمل**: منصة n8n لبناء سير عمل مخصص بدون برمجة
- 💬 **تكامل واتساب**: Evolution API للتواصل عبر واتساب
- 📦 **التخزين المؤقت**: Redis لتسريع العمليات
- 🐳 **سهولة النشر**: جميع الخدمات في حاويات Docker

## 🏗️ البنية التقنية

```
project-root/
├── docker-compose.yml          # تكوين جميع الخدمات
├── api/                        # تطبيق FastAPI
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── .gitignore
└── README.md
```

## 🔧 المتطلبات الأساسية

- Docker و Docker Compose
- اتصال بالإنترنت (لتحميل التبعيات)
- 4GB على الأقل من الذاكرة العشوائية (موصى به)

## 🚀 البدء السريع

### 1️⃣ تشغيل البيئة الكاملة

```bash
docker-compose up --build
```

### 2️⃣ الوصول للخدمات

بعد التشغيل، ستكون الخدمات متاحة كالتالي:

#### 🌐 الوصول الخارجي (من المتصفح):
| الخدمة | العنوان | الوصف |
|--------|---------|-------|
| 🎯 **n8n** | http://localhost:5678 | منصة الأتمتة وسير العمل |

#### 🔒 الوصول الداخلي فقط (من داخل n8n):
| الخدمة | العنوان الداخلي | الوصف |
|--------|-----------------|-------|
| 🌐 **FastAPI** | http://api:3333 | واجهة API لجلب المحتوى والبحث |
| 💬 **Evolution API** | http://evolution-api:8080 | واجهة واتساب API |
| 🔎 **SearxNG** | http://searxng:8888 | محرك البحث الخاص |
| 🗄️ **PostgreSQL** | postgres:5432 | قاعدة بيانات Evolution |
| 💾 **Redis** | redis:6379 | التخزين المؤقت |

> 🔐 **ملاحظة أمنية**: جميع الخدمات (FastAPI, Evolution, SearxNG, PostgreSQL, Redis) متاحة فقط داخل الشبكة الداخلية للحاويات ولا يمكن الوصول إليها من خارج Docker. هذا يحسّن الأمان ويمنع الوصول غير المصرح به.

### 3️⃣ بيانات الدخول لـ n8n

```
المستخدم: admin
كلمة المرور: StrongPassword123
```

> ⚠️ **تنبيه أمني**: يُنصح بتغيير كلمة المرور في ملف `docker-compose.yml` قبل الاستخدام الفعلي

## 📡 استخدام FastAPI

### نقطة نهاية `/fetch` - جلب محتوى موقع

**الطلب (POST):**
```json
{
  "url": "https://example.com"
}
```

**الاستجابة:**
```json
{
  "title": "Example Domain",
  "content": "محتوى الصفحة المستخرج بشكل نظيف...",
  "url": "https://example.com"
}
```

### نقطة نهاية `/search` - البحث وجلب النتائج

**الطلب (POST):**
```json
{
  "query": "الذكاء الاصطناعي",
  "maxResults": 5
}
```

**الاستجابة:**
```json
{
  "query": "الذكاء الاصطناعي",
  "results": [
    {
      "title": "عنوان النتيجة",
      "content": "محتوى الصفحة المستخرج...",
      "url": "https://example.com"
    }
  ]
}
```

## 🔌 استخدام Evolution API

- **عنوان API الداخلي**: http://evolution-api:8080 (من داخل n8n)
- **مفتاح المصادقة**: `local`
- **قاعدة البيانات**: PostgreSQL (مخزنة محلياً)
- **Redis**: مُفعّل للتخزين المؤقت
- **Webhook العام**: `http://n8n:5678/webhook/evolution`

## 🎨 استخدام n8n

### الإعدادات
- واجهة الويب: http://localhost:5678
- المصادقة: مُفعّلة (admin/StrongPassword123)
- الذاكرة: 4GB
- الحد الأقصى للبيانات: 64 MB
- المنطقة الزمنية: Asia/Jerusalem

### مثال على سير عمل في n8n:

#### 📌 استدعاء FastAPI من n8n:
1. أضف عقدة **HTTP Request**
2. اضبط URL على: `http://api:3333/fetch`
3. اختر Method: **POST**
4. أضف Body:
   ```json
   {
     "url": "https://example.com"
   }
   ```

#### 📌 استخدام SearxNG من n8n:
1. أضف عقدة **HTTP Request**
2. اضبط URL على: `http://api:3333/search`
3. اختر Method: **POST**
4. أضف Body:
   ```json
   {
     "query": "بحثك هنا",
     "maxResults": 5
   }
   ```

#### 📌 استخدام Evolution API من n8n:
- استخدم العنوان: `http://evolution-api:8080`
- مفتاح المصادقة: `local`

## 🔗 الاتصال بين الخدمات

جميع الخدمات متصلة عبر شبكة داخلية (`agent_net`) ويمكنها التواصل مع بعضها:

### 📡 عناوين الخدمات الداخلية:
```
FastAPI       → http://api:3333           (داخلي فقط)
Evolution API → http://evolution-api:8080 (داخلي فقط)
SearxNG       → http://searxng:8888       (داخلي فقط)
PostgreSQL    → postgres:5432             (داخلي فقط)
Redis         → redis:6379                (داخلي فقط)
n8n           → http://n8n:5678           (داخلي + خارجي: localhost:5678)
```

### 🔒 الأمان:
- **الخدمات الداخلية فقط** (FastAPI, Evolution, SearxNG, PostgreSQL, Redis): غير متاحة من خارج Docker
- **n8n فقط**: متاح من المتصفح على `http://localhost:5678`
- جميع الاتصالات الداخلية تتم عبر شبكة `agent_net` المعزولة

## 💾 التخزين والبيانات

| Volume | الاستخدام |
|--------|-----------|
| `api_data` | بيانات FastAPI الدائمة |
| `n8n_data` | سير العمل والإعدادات |
| `evolution_data` | ملفات Evolution API |
| `postgres_data` | قاعدة بيانات PostgreSQL (لـ Evolution) |
| `redis_data` | بيانات Redis الدائمة |
| `searxng_data` | إعدادات SearxNG |
| `./files` | ملفات n8n الثنائية |

## 🛠️ التخصيص والإعدادات

### زيادة ذاكرة n8n
في `docker-compose.yml`:
```yaml
NODE_OPTIONS: "--max-old-space-size=8192"  # 8GB
```

### تغيير المنطقة الزمنية
```yaml
GENERIC_TIMEZONE: Asia/Jerusalem  # أو أي منطقة أخرى
```

### تفعيل مصادقة SearxNG
```yaml
SEARXNG_ADMIN_PASSWORD: "كلمة_مرور_قوية"
```

## 🔄 إعادة البناء بعد التعديلات

```bash
docker-compose down
docker-compose up --build
```

## 📊 المراقبة وسجلات الأحداث

### عرض سجلات خدمة معينة
```bash
docker logs -f n8n
docker logs -f api_fastapi
docker logs -f evolution_api
```

### عرض سجلات جميع الخدمات
```bash
docker-compose logs -f
```

## ⚡ تحسين الأداء

- جميع الخدمات تستخدم شبكة داخلية لتحسين السرعة
- Redis مُفعّل للتخزين المؤقت
- n8n مُحسّن لمعالجة 4GB من البيانات
- Evolution API يستخدم SQLite للأداء الأفضل محلياً

## 🔒 الأمان

- تغيير كلمة مرور n8n الافتراضية
- تغيير مفتاح Evolution API في بيئة الإنتاج
- تفعيل مصادقة SearxNG عند الحاجة
- عدم كشف المنافذ للإنترنت مباشرة
- استخدام متغيرات البيئة لتخزين البيانات الحساسة

## 🐛 استكشاف الأخطاء

### المنفذ مُستخدم بالفعل
```bash
# تغيير المنفذ في docker-compose.yml
ports:
  - "3334:3333"  # بدلاً من 3333
```

### مشاكل الذاكرة
```bash
# زيادة ذاكرة Docker في الإعدادات
# أو تقليل NODE_OPTIONS في n8n
```

### Evolution API لا يتصل بـ Redis
```bash
# التحقق من تشغيل Redis
docker ps | grep redis
docker logs redis
```

## 📝 ملاحظات مهمة

- البيئة مُصممة للاستخدام المحلي والأحمال الخفيفة
- جميع المكونات stateless باستثناء Volumes
- آمن لإيقاف وإعادة تشغيل الحاويات
- البيانات محفوظة في Volumes حتى بعد حذف الحاويات

## 🤝 المساهمة

نرحب بجميع المساهمات! لا تتردد في فتح Issue أو Pull Request.

## 📄 الترخيص

هذا المشروع مفتوح المصدر.

## 🔗 روابط مفيدة

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [n8n Documentation](https://docs.n8n.io/)
- [Evolution API](https://evolution-api.com/)
- [SearxNG](https://docs.searxng.org/)

---

<div align="center">

**صُنع بـ ❤️ للمجتمع العربي**

</div>

</div>


