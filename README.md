# TenderSense AI Platform

TenderSense is a multi-agent AI system designed for Government Procurement Evaluation. It uses LangGraph for agent orchestration, FastAPI for the backend, and React/Vite for the frontend.

## Quick Start Guide

### 1. Start the Backend

The backend handles AI evaluations, database connections, and the REST API.

1. Open a terminal and navigate to the `backend` directory:
   ```bash
   cd backend
   ```
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the FastAPI server:
   ```bash
   uvicorn main:app --reload --port 8000
   ```
   *The backend API will be available at `http://localhost:8000`.*

### 2. Start the Frontend

The frontend contains the interactive dashboards for Government Administrators and Bidders.

1. Open a **new, separate terminal window** and navigate to the frontend directory:
   ```bash
   cd frontend/tendersense-ai-insights
   ```
2. Install the Node dependencies (using npm, bun, or pnpm):
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```
   *The frontend will be available at `http://localhost:5173`.*

## Architecture
- **Agents**: Orchestrator, Finance, Tech, Compliance, Validation, Fraud (LangGraph)
- **Backend**: FastAPI, Supabase (PostgreSQL), ChromaDB, PaddleOCR
- **Frontend**: React, TypeScript, Tailwind CSS, Framer Motion
