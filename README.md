# School Management System

This project provides a **Django 5.2.7** backend and a companion **Angular v20 (Material Design 3)** frontend for managing an educational institution.  It exposes a REST API for managing users, academic entities, financial transactions, visits, evaluations, dividends, notifications and more.  The frontend consumes this API to provide a responsive, role‑based user interface.

## Features

* JWT authentication with role‑based permissions.
* Comprehensive data model covering guardians, teachers, students, classes, courses, payments, expenses, payrolls, visitor logs, staff evaluations, dividend distributions and notifications.
* Auto‑generated API documentation (Swagger/OpenAPI) served at `/api/docs/`.
* Optional Docker support for local development via `Dockerfile` and `docker‑compose.yml` (not included here but can be added easily).
* CORS configuration for the Angular frontend via `django‑cors‑headers`.
* Filtering, searching and ordering using `django‑filter` and DRF built‑in filters.
* Environment variable management with `django‑environ`.
* Seed data management command for quick demo setup.

## Repository Structure

```
school_management/
├── backend/               # Django project
│   ├── manage.py          # Django management utility
│   ├── school_management_backend/  # Project package
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   ├── core/              # Custom user model and authentication
│   ├── people/            # Guardians, teachers and students
│   ├── school/            # Academic years, levels, classrooms, subjects, courses
│   ├── finance/           # Payment types, payments, expenses and payrolls
│   ├── visits/            # Visitor log and statistics
│   ├── evaluations/       # Evaluation criteria and staff evaluations
│   ├── dividends/         # Dividend distributions
│   ├── notifications/     # User notifications
│   └── tests/             # Example unit tests
├── frontend/              # Angular project (skeleton)
│   └── src/app/           # Angular source code
│       ├── interfaces/    # TypeScript interfaces for all entities defined in the data model
│       ├── services/      # Angular services for REST API interaction
│       ├── interceptors/  # HTTP interceptors (e.g. JWT token injector)
│       ├── guards/        # Route guards such as AuthGuard
│       └── components/    # (To be implemented) feature modules and UI components
├── README.md              # Project overview (this file)
└── SETUP.md               # Detailed setup instructions
```

## Quick Start

For detailed installation and configuration instructions, please refer to **SETUP.md**.  In summary, you will:

1. Create and activate a Python virtual environment.
2. Install backend dependencies from `requirements.txt`.
3. Configure environment variables in a `.env` file (see `.env.sample`).
4. Run database migrations.
5. (Optional) Seed the database with demo data.
6. Start the Django development server and the Angular development server.

## API Documentation

Once the server is running, navigate to `/api/docs/` in your browser to view the Swagger UI documenting all available endpoints and models.

## Postman Collection

A simple Postman collection is provided in `backend/postman_collection.json`.  It demonstrates how to call a few example endpoints (list users, create a user, retrieve a student, list courses).  Import this file into Postman or Thunder Client and configure the variables `base_url` and `jwt_token` to match your environment.  Use this collection as a starting point for exploring and testing the API.

## Contributing

Contributions are welcome!  Please open issues or pull requests to discuss improvements or report bugs.