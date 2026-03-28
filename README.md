# 🚀 GitHub Connector Project

A full-stack application that integrates with the GitHub API to fetch repositories and manage issues.

This project demonstrates:

* External API integration
* Authentication handling
* Clean backend architecture
* Modern frontend UI with React

---

## 🧰 Tech Stack

### 🔹 Backend

* Python
* FastAPI
* Requests
* python-dotenv

### 🔹 Frontend

* Next.js (TypeScript)
* React
* Tailwind CSS

### 🔹 API Integration

* GitHub REST API

---

## 📂 Project Structure

```
github-connector/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── routes/
│   │   ├── services/
│   │   ├── schemas/
│   │   └── utils/
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── app/
│   ├── components/
│   ├── services/
│   ├── types/
│   └── package.json
│
└── README.md
```

---

## 🔐 Authentication

This project uses a **GitHub Personal Access Token (PAT)**.

### Steps:

1. Go to GitHub Settings → Developer Settings → Personal Access Tokens
2. Generate a token with required permissions (repo access)
3. Add token in backend `.env` file

```
GITHUB_TOKEN=your_token_here
```

⚠️ Do NOT hardcode tokens in code.

---

## ⚙️ Backend Setup (FastAPI)

### 1. Navigate to backend

```
cd backend
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run server

```
uvicorn app.main:app --reload
```

### 4. Open API Docs

```
http://localhost:8000/docs
```
"C:\Users\Sunlight\Pictures\Screenshots\Screenshot (7).png"
---

## 🎨 Frontend Setup (Next.js)

### 1. Navigate to frontend

```
cd frontend
```

### 2. Install dependencies

```
npm install
```

### 3. Run frontend

```
npm run dev
```

### 4. Open in browser

```
http://localhost:3000
```
"C:\Users\Sunlight\Pictures\Screenshots\Screenshot (8).png"
---

## 🔗 API Endpoints

### 📌 Get Repositories

```
GET /api/repos
```

### 📌 Get Issues

```
GET /api/issues?owner=<owner>&repo=<repo>
```

### 📌 Create Issue

```
POST /api/issues
```

#### Request Body:

```json
{
  "owner": "username",
  "repo": "repository-name",
  "title": "Issue Title",
  "body": "Issue Description"
}
```

---

## 💡 Features

### ✅ Backend

* GitHub API integration
* Secure token handling
* Modular architecture (routes, services, schemas)
* Error handling

### ✅ Frontend

* Responsive UI with Tailwind CSS
* Repository listing
* Create Issue modal popup
* Component-based structure
* TypeScript support

---

## 🧪 Testing

You can test APIs using:

* FastAPI Swagger UI (`/docs`)
* Postman

---

## ⭐ Notes

This project is built as part of a backend + frontend assignment to demonstrate:

* API integration skills
* Clean code practices
* Full-stack development capability

---

## 🙌 Acknowledgements

* GitHub API Documentation
* FastAPI Documentation
* Next.js Documentation
