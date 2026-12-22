# InvenAI — AI Inventory & Procurement System

InvenAI is a lightweight full-stack ERP application for managing inventory, master supplier data, and Purchase Order (PO) transactions, integrated directly with an **AI Inventory Copilot** powered by **Google Gemini Function Calling (Tool Calling)**.

This project demonstrates a modern architecture separating the REST API backend (FastAPI + PostgreSQL) from the SPA/SSR frontend (Nuxt 4 + TypeScript + Tailwind CSS), containerized with **Docker Compose** for consistent deployment across environments.

---

## ✨ Key Features

- **Authentication & Authorization (JWT):** Secure registration and login using `bcrypt` password hashing, with JWT-based protection on API endpoints and Nuxt 4 route middleware.
- **Dashboard Overview:** Real-time KPI summary (Total SKUs, Total Suppliers, Total Purchase Orders, and Low Stock alerts `≤ 10`) accompanied by summary data tables.
- **Item Master Management:** Manage SKU lists, units, real-time search, low-stock filtering, and automatic status badges (*In Stock*, *Low Stock*, *Out of Stock*).
- **Supplier Master Management:** Manage supplier records including supplier code, name, contact phone number, and search functionality.
- **Purchase Orders (PO) & Auto Stock Update:** Create dynamic multi-item Purchase Orders (`DRAFT`). When **Receive Goods** is triggered, the status updates to `RECEIVED` and item stock levels in PostgreSQL increment automatically.
- **AI Inventory Copilot (Gemini Tool Calling):** A slide-over chat drawer connected directly to PostgreSQL. The AI automatically invokes database tools (`get_all_items_stock`, `get_low_stock_items`, `get_suppliers`, `get_purchase_orders`) to answer questions grounded in real-time data without hallucinations.
- **Clean Frontend Architecture:** Clear separation of concerns with API layers in `services/`, TypeScript definitions in `types/`, and global notifications via a reusable `ToastNotification` composable.
- **Dockerized Environment:** All services (PostgreSQL 16, FastAPI, and Nuxt 4) run in isolated containers with automated healthchecks and hot-reload support for local development.

---

## 🛠️ Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Backend** | Python 3.12, FastAPI, SQLAlchemy, PostgreSQL 16, Pydantic |
| **AI Integration** | Google GenAI SDK (`gemini-3.5-flash-lite` with Function Calling) |
| **Auth / Security** | JWT (`python-jose`), Password Hashing (`passlib[bcrypt]`) |
| **Frontend** | Nuxt 4, Vue 3, TypeScript, Tailwind CSS |
| **Markdown & Sanitization** | `marked`, `dompurify` |
| **Containerization** | Docker, Docker Compose (with persistent volume & healthchecks) |

---

## 📂 Project Structure

```text
inventory-ai-system/
├── backend/
│   ├── app/
│   │   ├── ai_service.py     # Gemini API integration & database tools
│   │   ├── auth.py           # JWT token & bcrypt hashing
│   │   ├── database.py       # PostgreSQL connection & SQLAlchemy session
│   │   ├── main.py           # FastAPI routing & endpoints
│   │   ├── models.py         # Database table models (SQLAlchemy)
│   │   └── schemas.py        # Request/response validation (Pydantic)
│   ├── .dockerignore
│   ├── .env.example          # Backend environment template
│   ├── Dockerfile            # FastAPI backend image build
│   └── requirements.txt
├── frontend/
│   ├── app/
│   │   ├── components/       # AiAssistant.vue, toastNotification.vue
│   │   ├── composables/      # useApi.ts, useToast.ts
│   │   ├── layouts/          # default.vue (Sidebar + Topbar + AI Drawer)
│   │   ├── middleware/       # auth.global.ts (Route protection)
│   │   ├── pages/            # index, items, suppliers, purchaseOrders, login
│   │   ├── services/         # authService, itemService, supplierService, poService, aiService
│   │   └── types/            # TypeScript interfaces
│   ├── .dockerignore
│   ├── .env.example          # Frontend environment template
│   ├── Dockerfile            # Nuxt 4 frontend image build
│   ├── nuxt.config.ts
│   └── package.json
├── .gitignore
├── docker-compose.yml        # Orchestration for db, backend, and frontend
└── README.md
```

---

## 🚀 Getting Started (Docker Compose)

### 1. Clone the Repository
```bash
git clone https://github.com/oginnn/inventory-ai-system.git
cd inventory-ai-system
```

### 2. Configure Environment Variables
Copy `.env.example` to `.env` inside both `backend/` and `frontend/`, then fill in the required values (especially `GEMINI_API_KEY` and `JWT_SECRET`):
```bash
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env
```

### 3. Build and Run All Containers
```bash
docker compose up --build -d
```

### 4. Access the Application
- **Frontend (Nuxt 4):** `http://localhost:3000`
- **Backend API (FastAPI):** `http://localhost:8000`
- **Swagger API Docs:** `http://localhost:8000/docs`

To monitor container logs in real time:
```bash
docker compose logs -f
```

---

## 🔌 API Endpoints Overview

| Module | Method | Endpoint | Description |
| :--- | :--- | :--- | :--- |
| **Auth** | `POST` | `/auth/register`, `/auth/login` | User registration & JWT login |
| **Items** | `GET / POST / PUT / DELETE` | `/items` | Manage item master data |
| **Suppliers** | `GET / POST / PUT / DELETE` | `/suppliers` | Manage supplier master data |
| **Purchase Orders** | `GET / POST` | `/purchase-orders` | List & create new POs (`DRAFT`) |
| **Purchase Orders** | `POST` | `/purchase-orders/{id}/receive` | Receive goods (`RECEIVED` & auto stock update) |
| **AI Copilot** | `POST` | `/ai/chat` | Chat with Gemini AI using database tools |

---

## 🤖 Sample AI Inventory Copilot Prompts

- *"Which items are running low or out of stock?"*
- *"List all available suppliers along with their contact numbers."*
- *"How many Purchase Orders are currently in DRAFT status?"*

## 📄 License

This project is open-source and available for educational and portfolio purposes.