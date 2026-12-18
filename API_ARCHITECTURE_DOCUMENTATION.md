# PollManager API Architecture Documentation

## Table of Contents
1. [Overview](#overview)
2. [Architecture Pattern](#architecture-pattern)
3. [Request Flow](#request-flow)
4. [Authentication & Authorization](#authentication--authorization)
5. [API Routes](#api-routes)
6. [Page Routes](#page-routes)
7. [Error Handling](#error-handling)
8. [Response Format](#response-format)
9. [Request/Response Examples](#requestresponse-examples)

---

## Overview

PollManager is a Flask-based polling application with a **Separation of Concerns** architecture that divides responsibilities into:

- **Page Routes**: Serve HTML templates for user interfaces
- **API Routes**: Handle JSON requests/responses for business logic
- **Services**: Contain core business logic and database operations
- **Models**: Define database schema and relationships
- **Decorators**: Implement authentication and authorization

### Technology Stack
- **Backend**: Flask, Flask-SQLAlchemy
- **Database**: SQLite/PostgreSQL
- **Authentication**: JWT (Flask-JWT-Extended)
- **Frontend**: Jinja2 templates with HTML/CSS/JavaScript

---

## Architecture Pattern

### Layered Architecture

```
┌─────────────────────────────────────┐
│       Browser / Frontend Client      │
└─────────────────────────────────────┘
           ↓                 ↓
    Page Routes        API Routes
    (HTML pages)       (JSON responses)
           ↓                 ↓
      ┌────────────────────────┐
      │  Decorators & Auth     │
      │  (JWT Validation)      │
      └────────────────────────┘
           ↓
      ┌────────────────────────┐
      │    Services Layer      │
      │ (Business Logic)       │
      └────────────────────────┘
           ↓
      ┌────────────────────────┐
      │    Models Layer        │
      │  (Database & ORM)      │
      └────────────────────────┘
           ↓
      ┌────────────────────────┐
      │   Database (SQLite)    │
      └────────────────────────┘
```

---

## Request Flow

### Complete Request Lifecycle

#### 1. **Page Route Request** (HTML Page)
```
User Browser
    ↓
GET /admin/dashboard (Page Route)
    ↓
page_bp.route("/admin/dashboard")
    ↓
render_template("admin/dashboard.html")
    ↓
HTML Page returned to browser
```

#### 2. **API Route Request** (JSON Data)
```
JavaScript (Frontend)
    ↓
POST /auth/admin/login (JSON)
    ↓
auth_bp.route("/auth/admin/login")
    ↓
Request validation
    ↓
AuthService.admin_login(data)
    ↓
Database query
    ↓
JWT token generation
    ↓
JSON response returned
```

#### 3. **Protected API Route Request** (With Authentication)
```
JavaScript (Frontend with Bearer Token)
    ↓
GET /admin/api/polls (JSON + JWT)
    ↓
admin_bp.route("/admin/api/polls")
    ↓
@admin_required decorator
    ↓
JWT verification
    ↓
Role check (ADMIN)
    ↓
Authorization passed ✓
    ↓
AdminService.get_polls()
    ↓
Database query
    ↓
JSON response returned
```

---

## Authentication & Authorization

### JWT (JSON Web Token) System

#### Token Structure
```
Header.Payload.Signature

Payload contains:
{
  "iss": "PollManager",
  "sub": "admin_id or voter_id",
  "role": "ADMIN" or "VOTER",
  "type": "access",
  "exp": timestamp
}
```

### Authentication Flow

#### Admin Login
```
1. Admin sends credentials
   POST /auth/admin/login
   {
     "email": "admin@example.com",
     "password": "password123"
   }

2. AuthService validates credentials
   - Check if admin exists
   - Verify password hash
   - Generate JWT token

3. Response with token
   {
     "success": true,
     "data": {
       "token": "eyJhbGc...",
       "admin_id": 1,
       "email": "admin@example.com"
     }
   }

4. Frontend stores token in localStorage
   localStorage.setItem("token", token)

5. Include in future requests
   Authorization: Bearer <token>
```

#### Voter Login
```
Same flow as Admin Login but:
- Authenticates against Voter model
- Returns VOTER role in JWT claims
- Different endpoint: /auth/voter/login
```

### Authorization Decorators

#### `@admin_required`
```python
# Location: app/decorators/roles.py

def admin_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        verify_jwt_in_request()        # Verify JWT exists
        claims = get_jwt()              # Extract payload
        
        if claims.get("role") != "ADMIN":  # Check role
            raise AuthorizationError("Admin access required")
        
        return function(*args, **kwargs)
    return wrapper
```

**Used by**: Admin API routes (`/admin/api/...`)

#### `@voter_required`
```python
# Location: app/decorators/roles.py

def voter_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        verify_jwt_in_request()        # Verify JWT exists
        claims = get_jwt()              # Extract payload
        
        if claims.get("role") != "VOTER":  # Check role
            raise AuthorizationError("Voter access required")
        
        return function(*args, **kwargs)
    return wrapper
```

**Used by**: Voter API routes (`/voter/api/...`)

---

## API Routes

### Route Structure

Routes are organized into **Blueprints** (modular route groups):

### 1. Authentication Routes (`auth_bp`)

**Base Path**: `/auth`

#### Admin Login
```
POST /auth/admin/login
Content-Type: application/json

Request:
{
  "email": "admin@example.com",
  "password": "securepass123"
}

Response (200 OK):
{
  "success": true,
  "data": {
    "token": "eyJhbGciOiJIUzI1NiIs...",
    "admin_id": 1,
    "email": "admin@example.com"
  }
}
```

#### Voter Login
```
POST /auth/voter/login
Content-Type: application/json

Request:
{
  "email": "voter@example.com",
  "password": "voterpass123"
}

Response (200 OK):
{
  "success": true,
  "data": {
    "token": "eyJhbGciOiJIUzI1NiIs...",
    "voter_id": 5,
    "name": "John Doe",
    "email": "voter@example.com"
  }
}
```

---

### 2. Admin API Routes (`admin_bp`)

**Base Path**: `/admin/api`
**Authentication**: `@admin_required`

#### Get All Polls
```
GET /admin/api/polls
Authorization: Bearer <admin_token>

Response (200 OK):
{
  "success": true,
  "data": [
    {
      "poll_id": 1,
      "title": "2024 Election",
      "description": "National election",
      "status": "ACTIVE",
      "result_declared": false,
      "created_by": 1,
      "created_at": "2024-01-15T10:30:00"
    },
    ...
  ]
}
```

#### Get Single Poll Details
```
GET /admin/api/polls/<poll_id>
Authorization: Bearer <admin_token>

Response (200 OK):
{
  "success": true,
  "data": {
    "poll_id": 1,
    "title": "2024 Election",
    "status": "ACTIVE",
    "result_declared": false,
    "parties": [
      {
        "party_id": 1,
        "party_name": "Party A",
        "poll_id": 1
      },
      ...
    ],
    "candidates": [
      {
        "candidate_id": 1,
        "candidate_name": "John Smith",
        "party_id": 1,
        "poll_id": 1,
        "manifesto": "Our vision..."
      },
      ...
    ],
    "voters": [
      {
        "voter_id": 5,
        "name": "Alice Brown",
        "email": "alice@example.com",
        "has_voted": true
      },
      ...
    ]
  }
}
```

#### Create Poll
```
POST /admin/api/polls
Authorization: Bearer <admin_token>
Content-Type: application/json

Request:
{
  "title": "City Mayor Election",
  "description": "Select the next city mayor"
}

Response (200 OK):
{
  "success": true,
  "message": "Poll created successfully",
  "data": {
    "poll_id": 3,
    "title": "City Mayor Election",
    "description": "Select the next city mayor",
    "status": "CREATED",
    "result_declared": false,
    "created_by": 1,
    "created_at": "2024-02-20T14:45:00"
  }
}
```

#### Add Party to Poll
```
POST /admin/api/polls/<poll_id>/parties
Authorization: Bearer <admin_token>
Content-Type: application/json

Request:
{
  "party_name": "Democratic Party"
}

Response (200 OK):
{
  "success": true,
  "message": "Party added successfully",
  "data": {
    "party_id": 2,
    "party_name": "Democratic Party",
    "poll_id": 1
  }
}

Errors (400 Bad Request):
- "Cannot add party after result is declared"
- "Party already exists"
- "Party name is required"
```

#### Add Candidate
```
POST /admin/api/polls/<poll_id>/candidates
Authorization: Bearer <admin_token>
Content-Type: application/json

Request:
{
  "candidate_name": "Alice Johnson",
  "party_id": 2,
  "manifesto": "I believe in sustainable development..."
}

Response (200 OK):
{
  "success": true,
  "message": "Candidate added successfully",
  "data": {
    "candidate_id": 3,
    "candidate_name": "Alice Johnson",
    "party_id": 2,
    "poll_id": 1,
    "manifesto": "I believe in sustainable development..."
  }
}

Errors (400 Bad Request):
- "Cannot add candidate after result is declared"
- "Candidate already exists"
- "Invalid party"
```

#### Upload Voters CSV
```
POST /admin/api/polls/<poll_id>/upload-voters
Authorization: Bearer <admin_token>
Content-Type: multipart/form-data

Form Data:
file: voters.csv

CSV Format (voters.csv):
name,email,password
John Doe,john@example.com,Pass123!@
Jane Smith,jane@example.com,Pass123!@

Response (200 OK):
{
  "success": true,
  "message": "Voters uploaded successfully",
  "data": {
    "inserted": 2,
    "skipped": 0
  }
}

Errors (400 Bad Request):
- "Cannot upload voters after result is declared"
- "No file provided"
- "Invalid CSV format"
```

#### Start Poll
```
POST /admin/api/polls/<poll_id>/start
Authorization: Bearer <admin_token>

Response (200 OK):
{
  "success": true,
  "data": {
    "message": "Poll started"
  }
}

Errors (400 Bad Request):
- "Poll cannot be started"
- "Add candidates first"
```

#### Stop Poll
```
POST /admin/api/polls/<poll_id>/stop
Authorization: Bearer <admin_token>

Response (200 OK):
{
  "success": true,
  "data": {
    "message": "Poll stopped"
  }
}

Errors (400 Bad Request):
- "Poll is not active"
```

#### Declare Result
```
POST /admin/api/polls/<poll_id>/declare-result
Authorization: Bearer <admin_token>

Response (200 OK):
{
  "success": true,
  "data": {
    "message": "Result declared"
  }
}

Errors (400 Bad Request):
- "Poll must be closed"
- "Result already declared"
```

#### View Poll Results
```
GET /admin/api/polls/<poll_id>/results
Authorization: Bearer <admin_token>

Response (200 OK):
{
  "success": true,
  "data": [
    {
      "candidate_name": "Alice Johnson",
      "party_name": "Democratic Party",
      "votes": 1250
    },
    {
      "candidate_name": "Bob Wilson",
      "party_name": "Republican Party",
      "votes": 980
    }
  ]
}
```

#### Check Poll Status
```
GET /admin/api/polls/<poll_id>/status
Authorization: Bearer <admin_token>

Response (200 OK):
{
  "success": true,
  "data": {
    "poll_id": 1,
    "title": "2024 Election",
    "status": "CLOSED",
    "result_declared": true
  }
}
```

---

### 3. Voter API Routes (`voter_bp`)

**Base Path**: `/voter/api`
**Authentication**: `@voter_required`

#### Get Active Polls
```
GET /voter/api/polls
Authorization: Bearer <voter_token>

Response (200 OK):
{
  "success": true,
  "data": [
    {
      "poll_id": 1,
      "title": "2024 Election",
      "description": "National election",
      "status": "ACTIVE"
    },
    ...
  ]
}
```

#### Get Poll Candidates
```
GET /voter/api/polls/<poll_id>/candidates
Authorization: Bearer <voter_token>

Response (200 OK):
{
  "success": true,
  "data": [
    {
      "candidate_id": 1,
      "candidate_name": "Alice Johnson",
      "party_name": "Democratic Party",
      "manifesto": "Sustainable development plan..."
    },
    {
      "candidate_id": 2,
      "candidate_name": "Bob Wilson",
      "party_name": "Republican Party",
      "manifesto": "Economic growth focus..."
    }
  ]
}
```

#### Cast Vote
```
POST /voter/api/polls/<poll_id>/vote
Authorization: Bearer <voter_token>
Content-Type: application/json

Request:
{
  "candidate_id": 1
}

Response (200 OK):
{
  "success": true,
  "data": {
    "message": "Vote cast successfully",
    "poll_id": 1,
    "candidate_id": 1
  }
}

Errors (400 Bad Request):
- "Already voted in this poll"
- "Poll not found"
- "Candidate not found"
- "Candidate not in this poll"
- "Poll is not active"
```

#### View Poll Results (Voter)
```
GET /voter/api/polls/<poll_id>/results
Authorization: Bearer <voter_token>

Response (200 OK):
{
  "success": true,
  "data": [
    {
      "candidate_name": "Alice Johnson",
      "party_name": "Democratic Party",
      "votes": 1250
    },
    {
      "candidate_name": "Bob Wilson",
      "party_name": "Republican Party",
      "votes": 980
    }
  ]
}

Errors (400 Bad Request):
- "Result not yet declared"
```

---

## Page Routes

### Page Route Structure

**Base Path**: `/` (No prefix)
**Authentication**: None (Pages are publicly accessible, but frontend handles access control)

Page routes serve **HTML templates** using Jinja2. They pass `poll_id` as a context variable when needed.

### Route Listing

#### Public Pages

| Route | Template | Purpose |
|-------|----------|---------|
| `/` | `home.html` | Landing page |
| `/admin/login` | `auth/admin_login.html` | Admin login form |
| `/voter/login` | `auth/voter_login.html` | Voter login form |

#### Admin Pages

| Route | Template | Purpose |
|-------|----------|---------|
| `/admin/dashboard` | `admin/dashboard.html` | Admin main dashboard |
| `/admin/create-poll` | `admin/create_poll.html` | Create new poll form |
| `/admin/polls-page` | `admin/polls.html` | List all polls |
| `/admin/polls-page/<poll_id>` | `admin/poll_details.html` | View poll details |
| `/admin/polls/<poll_id>/parties` | `admin/add_party.html` | Add party form |
| `/admin/polls/<poll_id>/candidates` | `admin/add_candidate.html` | Add candidate form |
| `/admin/polls/<poll_id>/candidates-list` | `admin/candidates.html` | List candidates |
| `/admin/polls/<poll_id>/upload-voters` | `admin/upload_voters.html` | Upload voters CSV |
| `/admin/polls/<poll_id>/voters` | `admin/voters.html` | List poll voters |
| `/admin/polls/<poll_id>/results` | `admin/results.html` | Poll results page |
| `/admin/polls/<poll_id>/view-result` | `admin/view_result.html` | View results |

#### Voter Pages

| Route | Template | Purpose |
|-------|----------|---------|
| `/voter/dashboard` | `voter/dashboard.html` | Voter main dashboard |
| `/voter/polls/<poll_id>` | `voter/poll_candidates.html` | View candidates for poll |
| `/voter/polls/<poll_id>/vote` | `voter/vote.html` | Vote casting page |
| `/voter/polls/<poll_id>/result` | `voter/result.html` | View results |

### Page Route Example

```python
@page_bp.route("/admin/dashboard")
def admin_dashboard():
    return render_template("admin/dashboard.html")
```

**Flow**:
1. User navigates to `/admin/dashboard`
2. Flask renders `templates/admin/dashboard.html`
3. Template loaded with JavaScript that:
   - Retrieves JWT token from localStorage
   - Calls API endpoints (`/admin/api/polls`)
   - Populates page with data

```html
<!-- Template Example: admin/dashboard.html -->
<script>
    const token = localStorage.getItem('token');
    
    fetch('/admin/api/polls', {
        headers: {
            'Authorization': `Bearer ${token}`
        }
    })
    .then(response => response.json())
    .then(data => {
        // Populate UI with poll data
    });
</script>
```

---

## Error Handling

### Custom Exception Hierarchy

```
AppError (Base - 400)
├── ValidationError (400)
├── AuthenticationError (401)
├── AuthorizationError (403)
└── NotFoundError (404)
```

### Exception Definitions

```python
# app/errors/exceptions.py

class AppError(Exception):
    status_code = 400
    def __init__(self, message="Application Error"):
        self.message = message

class ValidationError(AppError):
    status_code = 400  # Bad Request

class AuthenticationError(AppError):
    status_code = 401  # Unauthorized

class AuthorizationError(AppError):
    status_code = 403  # Forbidden

class NotFoundError(AppError):
    status_code = 404  # Not Found
```

### Error Handler Flow

```
Thrown Exception
    ↓
Error Handler (app/errors/handlers.py)
    ↓
Log error
    ↓
Rollback database session
    ↓
Return JSON error response
```

### Error Responses

#### Validation Error (400)
```json
{
  "success": false,
  "message": "Party name is required"
}
```

#### Authentication Error (401)
```json
{
  "success": false,
  "message": "Invalid credentials"
}
```

#### Authorization Error (403)
```json
{
  "success": false,
  "message": "Admin access required"
}
```

#### Not Found Error (404)
```json
{
  "success": false,
  "message": "Poll not found"
}
```

#### Server Error (500)
```json
{
  "success": false,
  "message": "Internal server error"
}
```

### Example Error Flow

```python
# In AdminService.add_party()
poll = Poll.query.get(poll_id)

if not poll:
    raise NotFoundError("Poll not found")  # 404

if poll.result_declared:
    raise ValidationError(
        "Cannot add party after result is declared"
    )  # 400

if existing_party:
    raise ValidationError("Party already exists")  # 400
```

**HTTP Response**:
```
Status Code: 404
Body: {
  "success": false,
  "message": "Poll not found"
}
```

---

## Response Format

### Standard Success Response

```json
{
  "success": true,
  "message": "Optional message",
  "data": {}
}
```

### Standard Error Response

```json
{
  "success": false,
  "message": "Error description"
}
```

### Response Status Codes

| Code | Meaning | When Used |
|------|---------|-----------|
| 200 | OK | Successful operation |
| 400 | Bad Request | Validation error, missing fields |
| 401 | Unauthorized | Invalid credentials, expired token |
| 403 | Forbidden | Insufficient permissions |
| 404 | Not Found | Resource doesn't exist |
| 500 | Server Error | Unexpected server error |

---

## Request/Response Examples

### Complete Workflow Example

#### 1. Admin Login

**Request**:
```bash
curl -X POST http://localhost:5000/auth/admin/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@example.com",
    "password": "AdminPass123!"
  }'
```

**Response** (200):
```json
{
  "success": true,
  "data": {
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "admin_id": 1,
    "email": "admin@example.com"
  }
}
```

---

#### 2. Create Poll

**Request**:
```bash
curl -X POST http://localhost:5000/admin/api/polls \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -d '{
    "title": "City Council Election 2024",
    "description": "Vote for your next city council"
  }'
```

**Response** (200):
```json
{
  "success": true,
  "message": "Poll created successfully",
  "data": {
    "poll_id": 5,
    "title": "City Council Election 2024",
    "status": "CREATED",
    "result_declared": false
  }
}
```

---

#### 3. Add Party

**Request**:
```bash
curl -X POST http://localhost:5000/admin/api/polls/5/parties \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token>" \
  -d '{
    "party_name": "Green Party"
  }'
```

**Response** (200):
```json
{
  "success": true,
  "message": "Party added successfully",
  "data": {
    "party_id": 10,
    "party_name": "Green Party",
    "poll_id": 5
  }
}
```

---

#### 4. Add Candidates

**Request**:
```bash
curl -X POST http://localhost:5000/admin/api/polls/5/candidates \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token>" \
  -d '{
    "candidate_name": "Sarah Green",
    "party_id": 10,
    "manifesto": "Clean energy initiative"
  }'
```

**Response** (200):
```json
{
  "success": true,
  "message": "Candidate added successfully",
  "data": {
    "candidate_id": 15,
    "candidate_name": "Sarah Green",
    "party_id": 10,
    "poll_id": 5
  }
}
```

---

#### 5. Upload Voters

**Request**:
```bash
curl -X POST http://localhost:5000/admin/api/polls/5/upload-voters \
  -H "Authorization: Bearer <token>" \
  -F "file=@voters.csv"
```

**CSV File** (voters.csv):
```
name,email,password
Alice Brown,alice@example.com,VoterPass123!
Bob White,bob@example.com,VoterPass123!
```

**Response** (200):
```json
{
  "success": true,
  "message": "Voters uploaded successfully",
  "data": {
    "inserted": 2,
    "skipped": 0
  }
}
```

---

#### 6. Start Poll

**Request**:
```bash
curl -X POST http://localhost:5000/admin/api/polls/5/start \
  -H "Authorization: Bearer <token>"
```

**Response** (200):
```json
{
  "success": true,
  "data": {
    "message": "Poll started"
  }
}
```

---

#### 7. Voter Login

**Request**:
```bash
curl -X POST http://localhost:5000/auth/voter/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "alice@example.com",
    "password": "VoterPass123!"
  }'
```

**Response** (200):
```json
{
  "success": true,
  "data": {
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "voter_id": 100,
    "name": "Alice Brown",
    "email": "alice@example.com"
  }
}
```

---

#### 8. Get Poll Candidates

**Request**:
```bash
curl -X GET http://localhost:5000/voter/api/polls/5/candidates \
  -H "Authorization: Bearer <voter_token>"
```

**Response** (200):
```json
{
  "success": true,
  "data": [
    {
      "candidate_id": 15,
      "candidate_name": "Sarah Green",
      "party_name": "Green Party",
      "manifesto": "Clean energy initiative"
    }
  ]
}
```

---

#### 9. Cast Vote

**Request**:
```bash
curl -X POST http://localhost:5000/voter/api/polls/5/vote \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <voter_token>" \
  -d '{
    "candidate_id": 15
  }'
```

**Response** (200):
```json
{
  "success": true,
  "data": {
    "message": "Vote cast successfully",
    "poll_id": 5,
    "candidate_id": 15
  }
}
```

---

#### 10. Stop Poll

**Request**:
```bash
curl -X POST http://localhost:5000/admin/api/polls/5/stop \
  -H "Authorization: Bearer <admin_token>"
```

**Response** (200):
```json
{
  "success": true,
  "data": {
    "message": "Poll stopped"
  }
}
```

---

#### 11. Declare Result

**Request**:
```bash
curl -X POST http://localhost:5000/admin/api/polls/5/declare-result \
  -H "Authorization: Bearer <admin_token>"
```

**Response** (200):
```json
{
  "success": true,
  "data": {
    "message": "Result declared"
  }
}
```

---

#### 12. View Results

**Request**:
```bash
curl -X GET http://localhost:5000/admin/api/polls/5/results \
  -H "Authorization: Bearer <admin_token>"
```

**Response** (200):
```json
{
  "success": true,
  "data": [
    {
      "candidate_name": "Sarah Green",
      "party_name": "Green Party",
      "votes": 250
    }
  ]
}
```

---

## Application Initialization

### Flask App Creation Process

```python
# run.py
app = create_app()
app.run(debug=True, host="0.0.0.0", port=5000)
```

### Create App Function

```python
# app/__init__.py
def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize extensions
    db.init_app(app)
    jwt.init_app(app)
    
    # Register error handlers
    register_error_handlers(app)
    
    # Register blueprints
    app.register_blueprint(page_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(voter_bp)
    
    return app
```

### Blueprint Registration Order

1. **page_bp** - Page routes (no prefix)
2. **auth_bp** - Auth routes (`/auth`)
3. **admin_bp** - Admin API routes (`/admin/api`)
4. **voter_bp** - Voter API routes (`/voter/api`)

---

## Summary

### Key Concepts

✅ **Separation of Concerns**: Routes, Services, and Models have distinct responsibilities

✅ **Blueprint Pattern**: Routes organized into logical modules

✅ **JWT Authentication**: Stateless token-based authentication

✅ **Role-Based Access**: Decorators enforce admin/voter permissions

✅ **Standardized Responses**: Consistent JSON format for all responses

✅ **Error Handling**: Centralized exception handling with meaningful messages

✅ **Two Types of Routes**:
- **Page Routes**: Serve HTML templates
- **API Routes**: Handle JSON requests with authentication

✅ **Database Security**: 
- Results declared prevents data tampering
- Voter can only see ACTIVE polls
- Results only shown when declared

This architecture ensures maintainability, scalability, and clear separation between frontend (pages) and backend (APIs).
