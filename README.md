# Full-Stack Hello World

A simple full-stack application demonstrating Next.js, FastAPI, and PostgreSQL integration.

## Stack

- **Frontend**: Next.js 15 with TypeScript
- **Backend**: Python FastAPI with SQLAlchemy (async)
- **Database**: PostgreSQL 16

## Project Structure

```
.
├── backend/
│   ├── main.py              # FastAPI application
│   ├── requirements.txt     # Python dependencies
│   └── Dockerfile
├── frontend/
│   ├── app/                 # Next.js app directory
│   ├── package.json
│   ├── tsconfig.json
│   └── Dockerfile
├── docker-compose.yml       # Local development setup
└── README.md
```

## Getting Started

### Prerequisites

- Docker and Docker Compose installed

### Running with Docker Compose

1. Clone the repository and navigate to the project directory:

```bash
cd hello-fullstack
```

2. Start all services:

```bash
docker-compose up --build
```

3. Access the application:
   - **Frontend**: http://localhost:3000
   - **Backend API**: http://localhost:8000
   - **API Docs**: http://localhost:8000/docs

The application will:
- Start PostgreSQL database
- Initialize the database with a "Hello World" message
- Start the FastAPI backend
- Start the Next.js frontend
- Display "Hello World" from the database on the homepage

### Stopping the Application

```bash
docker-compose down
```

To remove volumes (database data):

```bash
docker-compose down -v
```

## Local Development (without Docker)

### Backend

1. Navigate to backend directory:

```bash
cd backend
```

2. Create and activate virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Set environment variable and run:

```bash
export DATABASE_URL="postgresql+asyncpg://hello:hello123@localhost:5432/hellodb"
uvicorn main:app --reload
```

### Frontend

1. Navigate to frontend directory:

```bash
cd frontend
```

2. Install dependencies:

```bash
npm install
```

3. Run development server:

```bash
npm run dev
```

## API Endpoints

- `GET /api/message` - Returns the message from the database

## Environment Variables

### Backend
- `DATABASE_URL` - PostgreSQL connection string (default: `postgresql+asyncpg://hello:hello123@postgres:5432/hellodb`)

### Frontend
- `NEXT_PUBLIC_API_URL` - Backend API URL (default: `http://localhost:8000`)

## Features

- ✅ Async database operations with SQLAlchemy
- ✅ Automatic database initialization on startup
- ✅ CORS enabled for local development
- ✅ Modern dark UI design
- ✅ Dockerized for easy deployment
- ✅ TypeScript for type safety
