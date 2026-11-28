# Task 01: Build a Layered User Management API (FastAPI)

## Objective

In this task, you will build the **User Management API** we covered in the lecture. Instead of putting all code into a single file, you will organize the API into clean, simple layers:

* **`models/model.py`** — Stores our data (`fake_database` dictionary and `User` class).
* **`dto/dto.py`** — Defines Data Transfer Objects (Enums and Pydantic `BaseModel` schemas) to validate incoming requests and structure outgoing responses.
* **`services/service.py`** — Holds the business logic (checking for duplicate emails and saving new users).
* **`controllers/controller.py`** — Defines all API routes (`APIRouter`) that handle HTTP requests and return responses.
* **`main.py`** — Starts the FastAPI application, connects the router, and provides a `/health` endpoint.

---

## Step 1: Project Folder Setup

Work inside the `app/` folder (starter files are already prepared for you):

```text
app/
├── main.py
├── models/
│   └── model.py
├── dto/
│   └── dto.py
├── services/
│   └── service.py
└── controllers/
    └── controller.py
```

---

## Step 2: Build the Fake Database (`app/models/model.py`)

Open `app/models/model.py` and complete the following points:

1. Create a dictionary named `fake_database` with **3 initial users** using integer keys (`1`, `2`, `3`):
   * `1`: `{"name": "Alice", "age": 30, "email": "alice@example.com", "role": "admin"}`
   * `2`: `{"name": "Bob", "age": 25, "email": "bob@example.com", "role": "user"}`
   * `3`: `{"name": "Charlie", "age": 35, "email": "charlie@example.com", "role": "user"}`
2. Define a `User` class with type annotations for `id: int`, `name: str`, `age: int`, `email: str`, and `role: str`.

---

## Step 3: Build the Enums and Pydantic Schemas (`app/dto/dto.py`)

Open `app/dto/dto.py`, import `Enum` from `enum` and `BaseModel` from `pydantic`, and create:

1. **`UserRole(str, Enum)`** — Allowed user roles:
   * `ADMIN = "admin"`
   * `USER = "user"`
   * `GUEST = "guest"`
2. **`ResponseCode(str, Enum)`** — Standard API response codes:
   * `SUCCESS = "200"`
   * `CREATED = "201"`
   * `NOT_FOUND = "404"`
   * `ERROR = "500"`
3. **`ResponseStatus(str, Enum)`** — Standard API status strings:
   * `SUCCESS = "success"`
   * `ERROR = "error"`
   * `PENDING = "pending"`
4. **`User(BaseModel)`** — Request body model for creating a user:
   * `name: str`
   * `age: int`
   * `email: str`
   * `role: UserRole`
5. **`Response(BaseModel)`** — Standard JSON response wrapper:
   * `code: ResponseCode`
   * `status: ResponseStatus`
   * `message: str`
   * `data: dict | None = None`

---

## Step 4: Build the User Service (`app/services/service.py`)

Open `app/services/service.py`, import `fake_database` from `models.model` and `User` from `dto.dto`, and implement `create_user_service(user: User)`:

1. Loop through or check `fake_database.values()` to see if `user.email` already exists.
   * If the email is already taken, raise `ValueError("Email already exists")`.
2. Calculate the next user ID: `new_user_id = max(fake_database.keys()) + 1`.
3. Save the new user dictionary into `fake_database[new_user_id]` with keys `"name"`, `"age"`, `"email"`, and `"role"` (hint: use `user.role.value` so the string value is stored cleanly).
4. Return `new_user_id`.

---

## Step 5: Build the API Endpoints (`app/controllers/controller.py`)

Open `app/controllers/controller.py`, create `router = APIRouter()`, and add these **6 endpoints** one by one:

### Point 5.1 — Root Welcome Endpoint (`GET /`)

* Return `{"message": "Welcome to the Fleet Management API", "status": "online"}` with HTTP status `200 OK`.

### Point 5.2 — List Users with Query Parameters (`GET /user/`)

* Accept optional query parameters with default values:
  * `limit: int = 10`
  * `offset: int = 1`
  * `active: bool = True`
* Return `{"message": "List of users", "status": "available", "limit": limit, "offset": offset, "active": active}`.

### Point 5.3 — Get User by ID (`GET /user/{user_id}`)

* Accept `user_id: int` as a path parameter and set return type `-> Response`.
* Check if `user_id not in fake_database`:
  * If missing, raise `HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")`.
* Otherwise, return `Response(code=ResponseCode.SUCCESS, status=ResponseStatus.SUCCESS, message="User found", data=fake_database[user_id])`.

### Point 5.4 — Filter Users by Role (`GET /user/role/{role}`)

* Accept `role: UserRole` (so FastAPI automatically validates against `admin`, `user`, or `guest`).
* Return `{"message": f"Users with role: {role.value}", "status": "available"}`.

### Point 5.5 — Get User Details with Path & Query Validation (`GET /user/{user_id}/details`)

* Validate `user_id` using `Path(..., title="...", description="...", ge=1, le=10000)`.
* Validate optional `search_term` using `Query(None, title="...", description="...", min_length=3, max_length=50)`.
* Return `Response(code=ResponseCode.SUCCESS, status=ResponseStatus.SUCCESS, message=f"Detailed information for user id: {user_id}", data={"user_id": user_id, "search_term": search_term})`.

### Point 5.6 — Create a New User (`POST /user/`)

* Decorate with `@router.post("/user/", status_code=status.HTTP_201_CREATED)` and accept `user: User` in the request body.
* Check basic email format: if `"@" not in user.email`, raise `HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid email format")`.
* Call `create_user_service(user)` inside a `try ... except ValueError` block:
  * If `ValueError` is caught, raise `HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(err))`.
* Return `Response(code=ResponseCode.CREATED, status=ResponseStatus.SUCCESS, message=f"User created successfully with ID: {user_id}", data={"user_id": user_id})`.

---

## Step 6: Initialize the FastAPI App (`app/main.py`)

Open `app/main.py` and complete the following points:

1. Import `FastAPI` and `status` from `fastapi`, and import `router` from `controllers.controller`.
2. Initialize `app = FastAPI(title="Fleet Management API", description="A modern backend API for managing network infrastructure and devices.", version="1.0.0")`.
3. Register the router with `app.include_router(router, prefix="/api", tags=["API Endpoints"])`.
4. Add a `GET /health` endpoint returning `{"status": "healthy", "service": "fleet-api", "version": "1.0.0"}`.

---

## Step 7: Run and Test Your API

1. Navigate into your `app/` directory and start the server:

   ```bash
   cd app
   uvicorn main:app --reload
   ```

2. Open Swagger UI in your browser at:
   `http://127.0.0.1:8000/docs`
3. Test the following checklist in Swagger UI:
   * [ ] `GET /health` returns `200 OK` with `"status": "healthy"`.
   * [ ] `GET /api/` returns the welcome message.
   * [ ] `GET /api/user/` returns the default `limit=10`, `offset=1`, `active=true` (and try changing them).
   * [ ] `GET /api/user/1` returns Alice; `GET /api/user/99` returns `404 Not Found`.
   * [ ] `GET /api/user/role/admin` works, while an invalid role returns `422 Unprocessable Entity`.
   * [ ] `GET /api/user/2/details?search_term=network` works; try `user_id=0` or `search_term=ab` to see `Path`/`Query` validation errors.
   * [ ] `POST /api/user/` creates a new user (`201 Created`), rejects an email without `"@"` (`400 Bad Request`), and rejects a duplicate email (`400 Bad Request`).

> **Stuck?** Compare your code with the complete reference implementation inside [`solution/`](./solution/).
