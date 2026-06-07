# Classavo Microservices LMS

## Architecture

- Keycloak (OAuth2 / OpenID Connect)
- API Gateway
- Course Service
- Assessment Service
- Service-to-Service Authentication
- JWT Validation Middleware

## Services

### Course Service
Manages courses, chapters, enrollments, and progress.

### Assessment Service
Manages quizzes and assessments.

### API Gateway
Single entry point for frontend clients.

### Keycloak
Identity Provider implementing OAuth2 and OIDC.

## Authentication Flows

### User Authentication
Frontend -> Keycloak -> JWT

### Service Authentication
Assessment Service -> Keycloak (Client Credentials) -> Course Service

## Tech Stack

- Django REST Framework
- MySQL
- Keycloak
- OAuth2
- OpenID Connect
- JWT