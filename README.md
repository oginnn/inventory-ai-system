# InvenAI — AI Inventory & Procurement System

InvenAI adalah aplikasi full-stack ERP ringan untuk mengelola inventaris barang, master supplier, dan transaksi Purchase Order (PO) yang terintegrasi langsung dengan **AI Inventory Copilot** berbasis **Google Gemini Function Calling (Tool Calling)**.

Proyek ini dibangun untuk mendemonstrasikan arsitektur modern yang memisahkan backend REST API (FastAPI + PostgreSQL) dan frontend SPA/SSR (Nuxt 4 + TypeScript + Tailwind CSS) dengan lingkungan ter-containerisasi menggunakan **Docker Compose** agar mudah dijalankan dan konsisten di berbagai environment.

---

## ✨ Fitur Utama

- **Authentication & Authorization (JWT):** Registrasi dan login aman menggunakan `bcrypt` password hashing serta proteksi endpoint API dan *route middleware* Nuxt 4 berbasis JSON Web Token (JWT).
- **Dashboard Overview:** Ringkasan KPI secara *real-time* (Total SKU, Total Supplier, Total Purchase Order, dan peringatan Stok Menipis `≤ 10`) beserta kartu tabel ringkasan.
- **Master Barang (Items):** Pengelolaan daftar SKU barang, satuan, pencarian *real-time*, filter stok menipis, dan badge status otomatis (*Aman*, *Menipis*, *Habis*).
- **Master Supplier:** Manajemen data pemasok barang lengkap dengan kode supplier, nama, kontak telepon, dan fitur pencarian.
- **Purchase Orders (PO) & Auto Stock Update:** Pembuatan Purchase Order multi-item dinamis (`DRAFT`). Saat tombol **Terima Barang** ditekan, status berubah menjadi `RECEIVED` dan stok barang di PostgreSQL otomatis bertambah.
- **AI Inventory Copilot (Gemini Tool Calling):** Panel chat *slide-over drawer* yang terhubung langsung ke database PostgreSQL. AI dapat memanggil *tools* secara otomatis (`get_all_items_stock`, `get_low_stock_items`, `get_suppliers`, `get_purchase_orders`) untuk menjawab pertanyaan berbasis data asli tanpa halusinasi.
- **Clean Frontend Architecture:** Pemisahan layer API ke `services/`, definisi tipe data di `types/`, dan sistem notifikasi global menggunakan *reusable* `ToastNotification` composable.
- **Dockerized Environment:** Seluruh layanan (PostgreSQL 16, FastAPI, dan Nuxt 4) berjalan dalam container terisolasi dengan *healthcheck* otomatis dan *hot-reload* untuk pengembangan lokal.

---

## 🛠️ Tech Stack

| Layer | Teknologi |
| :--- | :--- |
| **Backend** | Python 3.12, FastAPI, SQLAlchemy, PostgreSQL 16, Pydantic |
| **AI Integration** | Google GenAI SDK (`gemini-3.5-flash-lite` dengan Function Calling) |
| **Auth / Security** | JWT (`python-jose`), Password Hashing (`passlib[bcrypt]`) |
| **Frontend** | Nuxt 4, Vue 3, TypeScript, Tailwind CSS |
| **Markdown & Sanitization** | `marked`, `dompurify` |
| **Containerization** | Docker, Docker Compose (dengan *persistent volume* & *healthcheck*) |

---

## 📂 Struktur Folder

```text
inventory-ai-system/
├── backend/
│   ├── app/
│   │   ├── ai_service.py     # Integrasi Gemini API & database tools
│   │   ├── auth.py           # JWT token & bcrypt hashing
│   │   ├── database.py       # Koneksi PostgreSQL & SQLAlchemy session
│   │   ├── main.py           # Routing & endpoint FastAPI
│   │   ├── models.py         # Model tabel database (SQLAlchemy)
│   │   └── schemas.py        # Validasi request/response (Pydantic)
│   ├── .dockerignore
│   ├── .env.example          # Template konfigurasi backend
│   ├── Dockerfile            # Build image backend FastAPI
│   └── requirements.txt
├── frontend/
│   ├── app/
│   │   ├── components/       # AiAssistant.vue, toastNotification.vue
│   │   ├── composables/      # useApi.ts, useToast.ts
│   │   ├── layouts/          # default.vue (Sidebar + Topbar + AI Drawer)
│   │   ├── middleware/       # auth.global.ts (Proteksi halaman)
│   │   ├── pages/            # index, items, suppliers, purchaseOrders, login
│   │   ├── services/         # authService, itemService, supplierService, poService, aiService
│   │   └── types/            # TypeScript interfaces
│   ├── .dockerignore
│   ├── .env.example          # Template konfigurasi frontend
│   ├── Dockerfile            # Build image frontend Nuxt 4
│   ├── nuxt.config.ts
│   └── package.json
├── .gitignore
├── docker-compose.yml        # Orkestrasi db, backend, dan frontend
└── README.md