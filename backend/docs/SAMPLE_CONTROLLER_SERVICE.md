# Sample Controller + Service Example

SkillSwap uses **routes** (FastAPI routers) as the HTTP layer and **services** for business logic. Below is a minimal example that mirrors the auth flow.

## 1. Route (HTTP layer)

```python
# app/routes/auth.py (excerpt)
@router.post("/login", response_model=Token)
async def login(
    data: LoginRequest,
    service: AuthService = Depends(auth_service),
):
    try:
        user, token = await service.login(data)
        return token
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))
```

- **Controller responsibility**: Parse request (Pydantic), call service, map errors to HTTP status codes, return response model.

## 2. Service (business logic)

```python
# app/services/auth_service.py (excerpt)
class AuthService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    async def login(self, data: LoginRequest) -> tuple[User, Token]:
        user = await self.user_repo.get_by_email(data.email)
        if not user or not verify_password(data.password, user.password_hash):
            raise ValueError("Invalid email or password")
        if not user.is_active:
            raise ValueError("Account is disabled")
        access = create_access_token(str(user.id), user.role.value)
        refresh = create_refresh_token(str(user.id))
        return user, Token(
            access_token=access,
            refresh_token=refresh,
            expires_in=settings.jwt_access_expire_minutes * 60,
        )
```

- **Service responsibility**: Orchestrate repos and core (JWT, password), enforce business rules, raise domain exceptions (e.g. `ValueError`).

## 3. Repository (data access)

```python
# app/repositories/user_repository.py (excerpt)
class UserRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_email(self, email: str) -> Optional[User]:
        result = await self.db.execute(
            select(User).where(User.email == email.lower())
        )
        return result.scalar_one_or_none()
```

- **Repository responsibility**: Run queries/mutations on the DB; no business logic.

## 4. Dependency injection

```python
def auth_service(db: AsyncSession = Depends(get_db)) -> AuthService:
    return AuthService(UserRepository(db))
```

The route receives `AuthService` via `Depends(auth_service)`; `get_db` provides the request-scoped DB session. This keeps the route thin and testable (you can inject a mock service in tests).
