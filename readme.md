# Data Analytics Dashboard

A full-stack Data Analytics Dashboard built using **Python, FastAPI, React, and SQLite** to process, analyze, and visualize business data from JSON, CSV, and XML files.

The application provides interactive visualizations, key performance indicators (KPIs), filtering options, data validation, and paginated order records.

## Project Objectives

- Process data from multiple file formats.
- Clean and transform raw business data.
- Combine orders, products, and shipment information.
- Calculate revenue and delivery performance.
- Present business insights through an interactive dashboard.

## Technologies Used

### Backend
- Python
- FastAPI
- Pandas
- SQLite
- Uvicorn
- HTTPX
- lxml

### Frontend
- React.js
- JavaScript
- HTML5
- CSS3
- Vite
- Axios
- Recharts
- Lucide React

### Data Formats
- JSON
- CSV
- XML

## Key Features

- Data ingestion through JSON, CSV, and XML APIs.
- Data cleaning and duplicate detection.
- Handling missing and invalid values.
- Joining orders, products, and shipment datasets.
- Automated revenue calculations.
- Delivery delay identification.
- Interactive KPI cards.
- Revenue trend visualization.
- Category-wise revenue analysis.
- Delivery performance charts.
- Date, category, and delivery status filters.
- Revenue vs Orders chart toggle.
- Paginated order details.
- Currency conversion using an external API.
- SQLite database integration.
- Loading and error handling in the frontend.

## Project Structure

NIIT_Data_Analytics_Dashboard/
│
├── backend/
│   ├── routes/
│   ├── services/
│   ├── database/
│   ├── data/
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   └── package.json
│
└── README.md

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd NIIT_Data_Analytics_Dashboard
```

### 2. Backend Setup

```bash
cd backend
python -m venv .venv
```

Activate the virtual environment:

**Windows:**
```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the backend:

```bash
python -m uvicorn main:app --reload
```

Backend URL: `http://127.0.0.1:8000`

API Documentation: `http://127.0.0.1:8000/docs`

### 3. Frontend Setup

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend URL: `http://localhost:5173`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/ingest/json` | Upload JSON data |
| POST | `/ingest/csv` | Upload CSV data |
| POST | `/ingest/xml` | Upload XML data |
| GET | `/analytics/summary` | Retrieve dashboard KPIs and analytics |
| GET | `/analytics/records` | Retrieve paginated order records |
| GET | `/analytics/records/all` | Retrieve all order records |
| GET | `/analytics/currency` | Convert currency |

## Dashboard Analytics

The dashboard provides:
- Total Orders
- Total Revenue
- Products Sold
- Delayed Orders
- Revenue Trends
- Category-wise Revenue
- Delivery Performance

## Learning Outcomes

Through this project, I gained practical experience in:

- Developing REST APIs using FastAPI.
- Building interactive dashboards using React.
- Processing and transforming JSON, CSV, and XML data.
- Performing data cleaning and validation using Pandas.
- Integrating frontend and backend applications.
- Working with SQLite databases.
- Creating data visualizations and business KPIs.

## Future Enhancements

- Advanced user authentication.
- More interactive dashboard filters.
- Automated data refresh.
- Improved reporting and export functionality.
- Deployment to a cloud platform.

## Author

Developed as a Data Analytics project using Python, FastAPI, React, and SQLite.

# Python
__pycache__/
*.py[cod]
.venv/
venv/

# Environment variables
.env

# Node
node_modules/
dist/

# Database
*.db

# Editor
.vscode/

# Operating system
.DS_Store
Thumbs.db