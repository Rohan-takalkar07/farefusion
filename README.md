# FareFusion - Ride Comparison & Fare Prediction

FareFusion is a web application that allows users to compare ride fares across different platforms (such as Uber, Ola, and Rapido) for various ride types (Auto, Cab, Bike). It uses historical data and predictive logic to suggest the best ride based on cost, wait time, and user ratings.

## 🚀 Features

- **Real-time Comparison**: Compare fares for Auto, Cab, and Bike rides.
- **Smart Suggestions**: Automatically identifies the "Best Ride" using a multi-factor ranking formula.
- **Route History**: View your past searches and the suggested best platforms for those routes.
- **Admin Dashboard**: Visual insights into ride trends, platform usage, and system stats.
- **Location Autocomplete**: Powered by Photon (OpenStreetMap) for easy address entry.
- **Theme Support**: Seamlessly switch between Dark and Light modes.

## 🛠️ Tech Stack

- **Backend**: Python (Flask)
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3 (Vanilla), JavaScript
- **APIs**: Photon (Geocoding), OSRM (Routing/Distance)

## 📋 Prerequisites

- Python 3.8+
- PostgreSQL
- `pip` (Python package manager)

## ⚙️ Setup & Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd farefusion/backend
   ```

2. **Set up Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**:
   Create a `.env` file in the `backend` directory with your database credentials:
   ```env
   DB_USER=postgres
   DB_PASSWORD=your_password
   DB_HOST=localhost
   DB_NAME=farefusion
   DB_PORT=5432
   ```

5. **Initialize Database**:
   ```bash
   python create_tables.py
   python seed.py
   ```

## 🏃 Running the Application

Start the Flask development server:
```bash
python app.py
```
Visit `http://127.0.0.1:5000` in your browser.

## 📈 Admin Access

To access the admin dashboard, ensure your user record has `is_admin=True` in the database, then navigate to `/admin-dashboard`.

---
© 2026 FareFusion. All Rights Reserved.
