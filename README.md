# Full Stack Developer Capstone Project

A dealership management application built with Django, React, and MongoDB.

## Project Structure

```
Final-catstone-project/
├── djangoproj/          # Django backend
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── djangoapp/           # Django app
│   ├── models.py        # CarMake, CarModel
│   ├── views.py         # Login, registration
│   └── urls.py
├── frontend/            # React frontend
│   ├── src/
│   │   └── components/
│   └── public/
└── database/            # Node.js + MongoDB microservice
    ├── app.js           # Express API
    ├── dealership.js    # Dealership model
    ├── review.js        # Review model
    └── inventory.js     # Inventory model
```

## Prerequisites

- Python 3.8+
- Node.js 16+
- MongoDB
- Django
- React

## Setup

### Backend (Django)
```bash
cd Final-catstone-project
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver  # Runs on localhost:8000
```

### Database Service (Node.js + MongoDB)
```bash
cd database
npm install
npm start  # Runs on localhost:3030
```

### Frontend (React)
```bash
cd frontend
npm install
npm start  # Runs on localhost:3000
```

## API Endpoints

### Django (localhost:8000)
- `POST /djangoapp/login` - User login
- `POST /djangoapp/registration` - User registration
- `POST /djangoapp/logout` - User logout

### Database (localhost:3030)
- `GET /fetchDealers` - Get all dealerships
- `GET /fetchDealers/:state` - Get dealerships by state
- `GET /fetchDealer/:id` - Get dealer by ID
- `GET /fetchReviews` - Get all reviews
- `GET /fetchReviews/dealer/:id` - Get reviews for a dealer
- `POST /insert_review` - Add a new review

## Features

- User authentication (login/logout/register)
- Dealership listing with state filtering
- Review system for dealerships
- Car inventory management

## License

MIT License