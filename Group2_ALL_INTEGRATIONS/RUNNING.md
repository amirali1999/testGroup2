# اجرای ALL_INTEGRATIONS (Docker + MinIO + Postgres)

این راهنما با تغییرات اخیر MinIO و Docker هم‌خوان است.

## پیش‌نیازها
- Docker Desktop (یا Docker Engine + Compose)

## 1) ساخت فایل `.env`
یک فایل `.env` کنار همین فایل بسازید و از `.env.example` الگو بگیرید.

نمونه‌ی حداقلی:
```env
SECRET_KEY=dev-secret-key-change-in-prod
DEBUG=True

# Postgres
POSTGRES_DB=process_mining_db
POSTGRES_USER=admin
POSTGRES_PASSWORD=adminpass
DATABASE_URL=postgres://admin:adminpass@db:5432/process_mining_db

# MinIO
USE_MINIO=True
MINIO_ROOT_USER=minioadmin
MINIO_ROOT_PASSWORD=minioadmin123
MINIO_ACCESS_KEY=minioadmin
MINIO_SECRET_KEY=minioadmin123
MINIO_BUCKET=event-logs
MINIO_ENDPOINT=http://minio:9000
MINIO_REGION=us-east-1
MINIO_USE_SSL=False
MINIO_VERIFY_SSL=False

# متغیرهای سازگاری (در صورت داشتن MINIO_* لازم نیست)
AWS_ACCESS_KEY_ID=minioadmin
AWS_SECRET_ACCESS_KEY=minioadmin123
AWS_STORAGE_BUCKET_NAME=event-logs
AWS_S3_ENDPOINT_URL=http://minio:9000
```

## 2) ساخت و اجرای سرویس‌ها
در مسیر `Shortcut/University/Process Mining/ProcessMining1404-main/ALL_INTEGRATIONS`:
```bash
docker compose up --build
```

این دستور سرویس‌های زیر را بالا می‌آورد:
- Django روی `http://localhost:8000`
- Postgres روی `localhost:5432`
- MinIO API روی `http://localhost:9000`
- کنسول MinIO روی `http://localhost:9001`

سرویس `minio-init` در صورت نبودن، باکت را می‌سازد.

## 3) اجرای migration ها
در ترمینال جدا:
```bash
docker compose exec web python manage.py migrate
```

## 4) (اختیاری) ساخت ادمین
```bash
docker compose exec web python manage.py createsuperuser
```

## 5) بررسی باکت MinIO
کنسول MinIO را باز کنید:
```
http://localhost:9001
```
با `MINIO_ROOT_USER` و `MINIO_ROOT_PASSWORD` وارد شوید.

باید باکت تعریف‌شده در `MINIO_BUCKET` را ببینید.

## نکات
- فایل‌های آپلودی داخل MinIO ذخیره می‌شوند.
- متادیتای فایل‌ها داخل Postgres ذخیره می‌شود (مدل‌های Django).
- اگر `USE_MINIO=False` باشد، ذخیره‌سازی به فایل‌سیستم محلی برمی‌گردد.
