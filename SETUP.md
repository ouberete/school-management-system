# Setup Instructions

Follow these instructions to get the School Management System running on your local machine.  These steps assume a Unix‑like environment and Python 3.10+.

## 1. Clone the repository

Clone or download the project code into a directory of your choice.  For example:

```bash
git clone <repository-url> school_management
cd school_management/backend
```

## 2. Create a virtual environment

It is recommended to isolate your Python dependencies.  Use `venv` or `virtualenv`:

```bash
python3 -m venv venv
source venv/bin/activate
```

## 3. Install Python dependencies

Install the required packages using `pip`.  Make sure you are in the `backend/` directory where `requirements.txt` is located.

```bash
pip install -r requirements.txt
```

If you plan to connect to a PostgreSQL database, ensure that the `psycopg2-binary` package installs correctly and that PostgreSQL is running and accessible.

## 4. Configure environment variables

Create a `.env` file in the `backend/` directory to store sensitive configuration.  Here is an example (`.env.sample`):

```env
# Django secret key
SECRET_KEY=your-secret-key

# Debug mode (True/False)
DEBUG=True

# Allowed hosts (comma separated)
ALLOWED_HOSTS=localhost,127.0.0.1

# Database configuration (PostgreSQL)
DATABASE_URL=postgres://<user>:<password>@localhost:5432/school_db

# CORS origins (comma separated, leave empty to allow all)
CORS_ALLOWED_ORIGINS=http://localhost:4200
```

During development you can omit `DATABASE_URL` to use the default SQLite database.  When deploying to production, set `DATABASE_URL` and configure your database accordingly.

## 5. Apply database migrations

Run the following commands to create the database schema:

```bash
python manage.py makemigrations
python manage.py migrate
```

## 6. Seed demo data (optional)

To populate the database with some example records (admin user, academic year, teacher, student, etc.), run:

```bash
python manage.py seed_demo_data
```

This command is idempotent and can be executed multiple times without creating duplicates.

## 7. Run the development server

Start the Django development server:

```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/api/v1/`.  The interactive API documentation is available at `http://localhost:8000/api/docs/`.

## 8. Frontend setup

The frontend code lives in the `frontend/` directory.  Ensure that **Node.js** (v18+) and **Angular CLI** (v20) are installed.  The provided Angular project is a **skeleton**: it contains TypeScript interfaces for all database entities, services for calling the REST API, a JWT HTTP interceptor and an authentication guard.  You are encouraged to scaffold additional modules and UI components using the Angular CLI (`ng generate component`, `ng generate module`, etc.) to build out the user interface.  To install dependencies and start the development server, run:

```bash
cd ../frontend
npm install
ng serve --open
```

This will start the Angular development server on `http://localhost:4200/` and automatically open it in your default browser.

To enable automatic addition of JWT tokens to API requests, register the `JwtInterceptor` in your application module.  Edit `app.module.ts` and add the following provider:

```ts
import { HTTP_INTERCEPTORS } from '@angular/common/http';
import { JwtInterceptor } from './interceptors/jwt.interceptor';

@NgModule({
  providers: [
    { provide: HTTP_INTERCEPTORS, useClass: JwtInterceptor, multi: true },
  ],
})
export class AppModule {}
```

To protect routes that require authentication, apply the `AuthGuard` to your route definitions:

```ts
const routes: Routes = [
  { path: 'dashboard', component: DashboardComponent, canActivate: [AuthGuard] },
  // other routes
];
```

## 9. Testing

Backend tests are written using `pytest`.  To run the tests:

```bash
cd backend
pytest
```

Frontend tests are written using Jasmine/Karma and can be run with:

```bash
cd ../frontend
ng test
```

## 10. Docker (optional)

If you wish to use Docker for local development, you can create a `Dockerfile` and `docker‑compose.yml` based on the requirements in the `README.md`.  Build and run containers with:

```bash
docker-compose up --build
```

This will spin up the Django application and PostgreSQL in separate containers.  Remember to set the environment variables in the `docker-compose.yml` file or mount a `.env` file into the container.