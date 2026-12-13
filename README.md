# FastAPI Calculator - Final Project

## Student Information

- Student: Kevin Bravo
- Course: IS 601 - Web Systems Development
- Semester: Fall 2026
- Project: Final Project

## Project Description

This project is a web-based calculator application developed using
Python, FastAPI, PostgreSQL, HTML, CSS, JavaScript, and Docker.

The purpose of this project is to demonstrate the concepts learned
throughout IS 601, including web development, database management,
user authentication, application security, automated testing,
containerization, and CI/CD.

The application allows users to create an account, log in, perform
mathematical calculations, manage their calculation history, update
their profile, change their password, and view usage statistics.

The project was developed from an empty project directory using the
concepts and development practices covered throughout the course.

## Project Links

- GitHub Repository:
  https://github.com/kevinnbravo9/FinalProject
- GitHub Actions:
  https://github.com/kevinnbravo9/FinalProject/actions
- Docker Hub:
  https://hub.docker.com/r/kevinbravor99/finalproject

## Main Features

### User Authentication

- User registration
- User login
- User logout
- JWT-based authentication
- Secure password hashing
- Protected API endpoints
- User-specific calculation history

### Calculator Operations

The calculator supports six mathematical operations:

| Operation | Example | Result |
|-----------|---------|--------|
| Addition | 10 + 5 | 15 |
| Subtraction | 10 - 8 | 2 |
| Multiplication | 8 * 5 | 40 |
| Division | 35 / 7 | 5 |
| Exponentiation | 2 ^ 5 | 32 |
| Modulus | 17 % 5 | 2 |

The calculator supports positive numbers, negative numbers,
zero, and decimal values.

Input validation prevents invalid calculations, including
division by zero, modulus by zero, and non-finite results.

### BREAD Operations

The application implements all five BREAD operations for
calculation management.

| Operation | Description |
|-----------|-------------|
| Browse | Display the user's saved calculations |
| Read | View the details of a specific calculation |
| Edit | Update an existing calculation |
| Add | Perform and save a new calculation |
| Delete | Remove a saved calculation |

Each calculation belongs to the authenticated user.
Users cannot access or modify calculations belonging
to another account.

## Advanced Features

### 1. User Profile Management

Users can update their username and email address directly
from the dashboard.

The application validates the updated information and prevents
duplicate usernames and email addresses.

Users can also change their password by providing their
current password and a new password.

After a successful password change, existing authentication
tokens are invalidated and the user must log in again.

### 2. Advanced Mathematical Operations

In addition to the four basic mathematical operations,
the calculator supports exponentiation and modulus.

Both operations include input validation and automated
tests for valid and invalid calculations.

### 3. Usage Statistics and Reports

The dashboard displays usage statistics based on the
authenticated user's saved calculations.

The report includes:

- Total number of saved calculations
- Most frequently used mathematical operation
- Number of calculations for each operation

The statistics are updated when a calculation is added,
edited, or deleted.

The report reflects the user's current saved calculation
history rather than deleted calculations.

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3.14 | Backend programming |
| FastAPI | Web application and REST API |
| PostgreSQL 15 | Database management |
| SQLAlchemy | Object-relational mapping |
| Alembic | Database schema migrations |
| Pydantic | Data validation and configuration |
| Jinja2 | HTML templates |
| HTML | Web page structure |
| CSS | Application styling |
| JavaScript | Frontend functionality |
| JWT | User authentication |
| Argon2 | Password hashing |
| Pytest | Automated backend testing |
| Pytest-Cov | Code coverage |
| Playwright | End-to-end browser testing |
| Docker | Application containerization |
| Docker Compose | Multi-container configuration |
| GitHub Actions | Automated CI/CD |
| Docker Hub | Docker image distribution |

## Project Structure

```text
FinalProject/
├── app/
│   ├── auth/
│   │   ├── dependencies.py
│   │   ├── jwt.py
│   │   ├── routes.py
│   │   └── security.py
│   ├── core/
│   │   └── config.py
│   ├── models/
│   │   ├── calculation.py
│   │   └── user.py
│   ├── operations/
│   │   ├── calculator.py
│   │   ├── reports.py
│   │   └── routes.py
│   ├── schemas/
│   │   ├── calculation.py
│   │   ├── report.py
│   │   ├── token.py
│   │   └── user.py
│   ├── database.py
│   ├── database_init.py
│   └── main.py
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       ├── calculations.js
│       ├── dashboard.js
│       ├── history.js
│       ├── login.js
│       ├── profile.js
│       ├── register.js
│       └── reports.js
├── templates/
│   ├── dashboard.html
│   ├── index.html
│   ├── layout.html
│   ├── login.html
│   └── register.html
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── e2e/
│   └── conftest.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── migrations/
│   ├── versions/
│   │   └── f5c70a771e48_create_users_and_calculations_tables.py
│   ├── env.py
│   ├── README
│   └── script.py.mako
├── alembic.ini
├── .env.example
├── .gitignore
├── .dockerignore
├── Dockerfile
├── Dockerfile.test
├── docker-compose.yml
├── pytest.ini
├── requirements.txt
└── README.md
```

The application is organized into separate modules to keep
authentication, database models, validation, calculator logic,
API endpoints, and frontend functionality independent.

## Application Architecture

The application uses a client-server architecture.

```text
Web Browser
    |
HTML, CSS and JavaScript
    |
FastAPI REST API
    |
Authentication and Business Logic
    |
SQLAlchemy
    |
PostgreSQL Database
```

The frontend communicates with the backend through HTTP
requests. FastAPI processes the requests, validates the
provided information, and communicates with PostgreSQL
through SQLAlchemy.

## Database Design

The application uses two main database tables.

### Users Table

| Field | Description |
|-------|-------------|
| id | Unique user identifier |
| username | Unique username |
| email | Unique email address |
| hashed_password | Secure password hash |
| token_version | Authentication token version |
| created_at | Account creation date |

### Calculations Table

| Field | Description |
|-------|-------------|
| id | Unique calculation identifier |
| user_id | Identifier of the calculation owner |
| operation | Mathematical operation |
| operands | Numbers used in the calculation |
| result | Calculation result |
| created_at | Calculation creation date |
| updated_at | Last modification date |

The relationship between users and calculations is
one-to-many.

```text
User (1) -------- (0..*) Calculation
```

A user can have multiple calculations, but each calculation
belongs to one user.

## Installation

### Prerequisites

- Git
- Docker and Docker Compose
- Python 3.14 for local development and backend testing

### Step 1: Clone the Repository

```bash
git clone https://github.com/kevinnbravo9/FinalProject.git
cd FinalProject
```

### Step 2: Configure Environment Variables

Create a local environment file using the provided example.

```bash
cp .env.example .env
```

Open the `.env` file and replace the example password
and JWT secret with your own values.

The database password must match in POSTGRES_PASSWORD,
DATABASE_URL, and TEST_DATABASE_URL.

Use a URL-safe password to avoid connection string
formatting problems.

A random JWT secret can be generated using:

```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```

Copy the generated value into JWT_SECRET_KEY.

The actual `.env` file should never be committed to GitHub.

The example configuration uses the following database names:

- Application database: final_project_db
- Testing database: final_project_test_db

## Running with Docker Compose

Docker Compose is the recommended method for running
the complete application.

The web container automatically applies Alembic migrations
before starting the FastAPI application.

Build and start the services:

```bash
docker compose up --build -d
```

Check the container status:

```bash
docker compose ps
```

Both the web and database services should become healthy.
Wait until both services are healthy before opening the application.

Open the application in a web browser:

```text
http://127.0.0.1:8016
```

The interactive API documentation is available at:

```text
http://127.0.0.1:8016/docs
```

The health endpoint is available at:

```text
http://127.0.0.1:8016/health
```

View application logs:

```bash
docker compose logs web
```

Stop the application:

```bash
docker compose down
```

The PostgreSQL data is stored in a persistent Docker volume.
Stopping the containers does not remove the saved data.

Avoid using `docker compose down -v` unless you intentionally
want to delete the database volume.

## Running Locally

The application can also run directly using Python while
PostgreSQL runs in Docker.

Start the database:

```bash
docker compose up -d db
```

Create a virtual environment:

```bash
python3.14 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Wait until PostgreSQL is healthy.

Apply database migrations:

```bash
alembic upgrade head
```

Start the application:

```bash
uvicorn app.main:app --reload --port 8015
```

Open:

```text
http://127.0.0.1:8015
```

The local application uses port 8015, while the Docker Compose
web service uses port 8016.

PostgreSQL is available on host port 5435.


## Database Migrations

Alembic manages changes to the PostgreSQL database schema.
The initial migration creates the users and calculations
tables with their indexes, constraints, and relationships.

The initial revision is `f5c70a771e48`.

### Apply Migrations

With PostgreSQL running and the virtual environment
activated, apply migrations:

    alembic upgrade head

Check the current revision and schema consistency:

    alembic current
    alembic check

### Create a New Migration

After modifying the SQLAlchemy models, generate a migration:

    alembic revision --autogenerate -m "Describe database changes"

Review the generated file in migrations/versions before
applying it with:

    alembic upgrade head

These are examples for future schema changes.
No additional migration is required for the current project.

### Reverse a Migration

On a disposable testing database, reverse the latest migration:

    alembic downgrade -1

Reapply the migration:

    alembic upgrade head

Downgrading may remove tables, columns, or saved data.
Always review migrations and back up important data.

### Existing Databases

For a database created before Alembic was introduced,
back up the database and verify that its schema matches
the initial migration.

Only when the existing schema matches, register the revision:

    alembic stamp f5c70a771e48

This records the revision without recreating existing tables.
Do not stamp an empty or incompatible database.

### Docker and Automated Migration Testing

Docker automatically applies migrations before starting
Uvicorn.

Check the migration revision inside Docker:

    docker compose exec -T web alembic current

Check schema consistency:

    docker compose exec -T web alembic check

GitHub Actions verifies migration upgrades, schema consistency,
downgrades, and re-upgrades before running application tests.

The initial migration was also verified against a fresh
PostgreSQL database containing no existing user or calculation
records.

The database initialization helper remains available for
automated testing.

## API Endpoints

### Application Pages

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Home page |
| GET | /register | Registration page |
| GET | /login | Login page |
| GET | /dashboard | Dashboard page |
| GET | /health | Application health |
| GET | /docs | Interactive API documentation |

### Authentication and Profile Endpoints

| Method | Endpoint | Description | Authentication |
|--------|----------|-------------|----------------|
| POST | /register | Register a user | No |
| POST | /login | Authenticate a user | No |
| GET | /users/me | View user profile | Yes |
| PUT | /users/me | Update user profile | Yes |
| PUT | /users/me/password | Change password | Yes |

### Calculation Endpoints

| Method | Endpoint | BREAD Operation |
|--------|----------|-----------------|
| GET | /calculations | Browse |
| GET | /calculations/{id} | Read |
| PUT | /calculations/{id} | Edit |
| POST | /calculations | Add |
| DELETE | /calculations/{id} | Delete |

All calculation endpoints require authentication.

### Report Endpoint

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /reports/usage | View user usage statistics |

The report endpoint requires authentication.

## API Request Examples

### Register a User

POST /register

```json
{
  "username": "exampleuser",
  "email": "example@example.com",
  "password": "ExamplePassword123"
}
```

### Login

POST /login

The login endpoint accepts form data containing
the username and password.

A successful login returns a JWT access token.

Protected requests must include the token in the
Authorization header:

```text
Authorization: Bearer YOUR_ACCESS_TOKEN
```

### Add a Calculation

POST /calculations

```json
{
  "operation": "exponentiation",
  "operands": [2, 5]
}
```

Expected calculation result:

```text
32
```

### Update a Calculation

PUT /calculations/{id}

```json
{
  "operation": "multiplication",
  "operands": [6, 5]
}
```

Expected updated result:

```text
30
```

### Update User Profile

PUT /users/me

```json
{
  "username": "updateduser",
  "email": "updated@example.com"
}
```

### Change Password

PUT /users/me/password

```json
{
  "current_password": "ExamplePassword123",
  "new_password": "NewExamplePassword123"
}
```

The passwords in these examples are demonstration values only.

## Frontend

The application includes a home page, registration page,
login page, and dashboard.

The dashboard provides access to:

- Calculator
- Calculation history
- Calculation details
- Editing and deleting calculations
- Usage statistics
- Profile management
- Password management
- Logout

JavaScript is used to communicate with the backend API,
validate user input, display messages, and update the
dashboard without requiring a complete page reload.

CSS provides a consistent layout and responsive styling.

## Application Security

Security was an important part of the development process.

The application implements the following security measures:

### Password Hashing

Passwords are hashed using Argon2 before being stored
in PostgreSQL.

Plain-text passwords are not stored in the database.

### JWT Authentication

Users receive a JWT access token after successful login.

The token expires after 30 minutes.

Protected endpoints validate the token before allowing
access to user information or calculations.

### Password Change Security

The current password must be verified before a user can
change their password.

The new password must be different from the current password.

The token version is updated after a successful password
change, invalidating previously issued tokens.

### Authorization

Every calculation is associated with a user.

The backend verifies ownership before allowing a calculation
to be viewed, edited, or deleted.

### Input Validation

Pydantic schemas and frontend validation are used to
validate user information and calculation inputs.

The backend also checks for invalid mathematical results.

### Environment Variables

Database credentials and JWT secrets are managed through
environment variables.

Sensitive environment files are excluded from Git and
Docker build contexts.

GitHub repository secrets are used for Docker Hub
authentication during CI/CD.

### Docker Security

The production Docker container runs as a non-root user
named appuser.

The web application and PostgreSQL ports are bound to
the local host in the Docker Compose configuration.

### Frontend Security

The access token is stored in sessionStorage and removed
when the user logs out.

The dashboard checks authentication before displaying
protected user information.

Dynamic user information is displayed using textContent.

## Automated Testing

The project includes unit tests, integration tests, and
end-to-end browser tests.

### Test Results

| Test Category | Passing Tests |
|---------------|---------------|
| Unit tests | 102 |
| Integration tests | 119 |
| Unit and integration tests | 221 |
| Playwright E2E tests | 47 |
| Total automated tests | 268 |

Backend statement coverage: 100% (298 of 298 statements).

The backend coverage result applies to the Python application
code and does not represent JavaScript code coverage.

### Unit Testing

Unit tests cover:

- Password change logic, including incorrect current passwords,
  password reuse, secure hashing, and token version updates.
- Usage report generation, including empty history, individual
  operations, multiple operations, and tied operation counts.

- All six calculator operations
- Mathematical edge cases
- Invalid mathematical operations
- Pydantic schema validation
- Password hashing and verification
- JWT creation and validation
- Invalid and expired authentication tokens

### Integration Testing

Integration tests cover:

- User registration and login
- Duplicate account validation
- Profile updates
- Password changes
- Token invalidation
- All five BREAD operations
- Calculation ownership and authorization
- Database persistence
- Usage statistics
- Application pages and static resources
- Database initialization

### End-to-End Testing

Playwright tests verify complete browser workflows, including:

- Home page navigation
- Registration
- Login and logout
- Dashboard authentication
- Calculator operations
- Calculation history
- Viewing, editing, and deleting calculations
- Profile management
- Password changes
- Usage statistics
- Invalid input and error messages
- Persistence after refreshing the browser

Positive, negative, and edge cases are included throughout
the automated test suite.

## Running the Tests

### Prepare the Testing Database

Start PostgreSQL:

```bash
docker compose up -d db
```

For a fresh installation, create the separate testing database:

```bash
docker compose exec db psql -U final_user -d postgres \
-c "CREATE DATABASE final_project_test_db;"
```

If the testing database already exists, this step can
be skipped.

The testing database is separate from the application database.

The test fixtures create and remove tables during testing.
Never configure TEST_DATABASE_URL to point to a database
containing important application data.

### Run Unit and Integration Tests

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Run the backend tests:

```bash
pytest tests/unit tests/integration -v
```

Run the backend tests with coverage:

```bash
pytest tests/unit tests/integration \
--cov=app --cov-report=term-missing
```

Generate an HTML coverage report:

```bash
pytest tests/unit tests/integration \
--cov=app --cov-report=html
```

The HTML report is generated in the htmlcov directory.

### Run Playwright Tests Locally

Install the Chromium browser:

```bash
python -m playwright install chromium
```

Run the browser tests:

```bash
pytest tests/e2e -v
```

The E2E test fixtures start a separate application server
using the testing database.

Port 8000 must be available when running these tests locally.

### Run Playwright Tests with Docker

A separate testing Dockerfile is provided for environments
where Playwright cannot run directly on the host operating
system.

Build the testing image:

```bash
docker build -f Dockerfile.test -t finalproject-test .
```

Load the local environment variables:

```bash
set -a
source .env
set +a
```

Run the browser tests inside Docker:

```bash
docker run --rm \
--network finalproject_default \
-e DATABASE_URL="postgresql+psycopg://${POSTGRES_USER}:${POSTGRES_PASSWORD}@db:5432/final_project_test_db" \
-e TEST_DATABASE_URL="postgresql+psycopg://${POSTGRES_USER}:${POSTGRES_PASSWORD}@db:5432/final_project_test_db" \
-e JWT_SECRET_KEY="local-e2e-testing-secret" \
finalproject-test \
pytest tests/e2e -v
```

This command assumes the default Compose project name
is finalproject.

If a different Compose project name is used, update the
Docker network name accordingly.

Backend and E2E tests should not run at the same time
because they use the same testing database.

## CI/CD Pipeline

GitHub Actions is used to automate testing, security
scanning, and Docker image publishing.

The workflow is located at .github/workflows/ci.yml.

The pipeline is divided into three jobs.

### 1. Tests

- Checkout the GitHub repository.
- Configure Python 3.14.
- Start a PostgreSQL testing service.
- Install project dependencies.
- Apply and verify Alembic migrations.
- Test migration downgrade and re-upgrade.
- Run unit and integration tests with coverage.
- Install Playwright and Chromium dependencies.
- Run end-to-end browser tests.

### 2. Security

The security job runs after all automated tests pass.

- Build the Docker image for security scanning.
- Scan the image using Trivy.
- Check for HIGH and CRITICAL vulnerabilities.
- Fail the job if vulnerabilities with available fixes
  are detected at these severity levels.

Vulnerabilities without available fixes are ignored
by the configured scan. A successful scan does not
guarantee that the application is free of vulnerabilities.

### 3. Deploy

The deployment job runs only after the testing and
security jobs succeed.

- Configure Docker Buildx.
- Authenticate with Docker Hub.
- Build the production Docker image.
- Publish the latest and Git commit SHA image tags.

The deployment job only runs for pushes to the main
branch. Pull requests run automated tests and security
scanning without publishing a Docker image.

Docker Hub authentication uses the following GitHub secrets:

- DOCKERHUB_USERNAME
- DOCKERHUB_TOKEN

The credentials are not included in the source code.

## Docker Hub

The production Docker image is published at:

https://hub.docker.com/r/kevinbravor99/finalproject

Download the latest image:

```bash
docker pull kevinbravor99/finalproject:latest
```

The published image is available for the linux/amd64
architecture.

Each successful deployment publishes two tags:

- latest
- Git commit SHA

The commit SHA tag identifies the source code version
associated with the published image.

### Run the Published Image

First, configure the `.env` file and start PostgreSQL:

```bash
docker compose up -d db
```

Load the local environment variables:

```bash
set -a
source .env
set +a
```

Run the published image on port 8017:

```bash
docker run -d \
--name finalproject-published \
--network finalproject_default \
--env-file .env \
-e DATABASE_URL="postgresql+psycopg://${POSTGRES_USER}:${POSTGRES_PASSWORD}@db:5432/${POSTGRES_DB}" \
-p 127.0.0.1:8017:8000 \
kevinbravor99/finalproject:latest
```

Open:

```text
http://127.0.0.1:8017
```

Stop and remove the published application container:

```bash
docker stop finalproject-published
docker rm finalproject-published
```

These commands do not remove the PostgreSQL database.

## Manual Deployment Verification

The application was also tested manually through
Docker Compose.

The following browser workflows were verified:

- User registration
- User login
- Exponentiation
- Modulus
- Calculation history
- Usage statistics
- Persistence after refreshing
- Calculation deletion
- User logout

All nine manual browser checks passed.

Both Docker Compose services were healthy, and the
application successfully connected to PostgreSQL.

The published Docker image was downloaded and inspected
to verify its architecture and non-root user configuration.

## Fresh Installation Verification

The project was tested from a fresh GitHub repository clone
using independent environment credentials, Docker containers,
and a new PostgreSQL database volume.

The following checks passed:

- Docker Compose build and startup
- Automatic database table creation
- All six application page and health endpoints
- User registration and login
- Exponentiation and modulus calculations
- Calculation history and usage statistics
- Database persistence
- User logout
- Separate testing database creation
- Published Docker Hub image startup
- Non-root container user verification
- Published application health endpoint

The temporary testing environment was separate from the
original development environment.

## Known Limitations

The calculator currently supports two operands per
calculation.

Usage statistics are based on the current saved
calculation history.

The application is configured for local development
and demonstration. A public production deployment would
require additional measures such as HTTPS, rate limiting,
and production infrastructure configuration.

The production image uses the shared requirements file,
which includes development and testing dependencies.

A Playwright-related pytest deprecation warning was
observed during browser testing. The browser tests
completed successfully despite the warning.

## Project Reflection

Working on this final project helped me better understand how the
backend, frontend, database, and automated tests work together in
a complete web application. Instead of implementing only one
advanced feature, I decided to implement all three to apply more
of the concepts learned throughout the semester.

One of the biggest challenges was making sure that the application
worked correctly in different environments, especially when running
the Playwright tests and configuring Docker. I also learned how
important it is to test invalid inputs and unauthorized requests
instead of only testing successful scenarios.

Implementing Alembic helped me understand how database changes can
be managed without losing existing data. Working with GitHub Actions
also helped me understand the importance of automated testing and
deployment.

If I continued developing this application, I would improve the
user interface and explore additional security measures. Overall,
this project helped me connect the different topics covered in
class and better understand the process of developing, testing,
and deploying a complete application.

## Conclusion

This project brings together the main concepts covered
throughout IS 601.

The application provides a complete calculator system
with user authentication, calculation management,
database persistence, advanced mathematical operations,
profile management, and usage statistics.

Automated testing helped verify the functionality,
security, and reliability of the application.

Alembic helped me understand how database schema changes
can be managed through version-controlled migrations.

Docker and GitHub Actions made it possible to automate
the testing, building, and publishing process.

Developing this project helped me improve my understanding
of how the frontend, backend, database, testing tools,
and deployment process work together in a complete
web application.
