# EventHub API

[![CI](https://github.com/the projectinc/eventhub-api/actions/workflows/ci.yml/badge.svg)](https://github.com/the projectinc/eventhub-api/actions)
[![codecov](https://codecov.io/gh/the projectinc/eventhub-api/branch/main/graph/badge.svg)](https://codecov.io/gh/the projectinc/eventhub-api)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-00a393.svg)](https://fastapi.tiangolo.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Event management REST API platform with calendar views, RSVP system, and venue management.

## Features

- 📅 **Event Management**: Create, update, and manage events with full CRUD operations
- 🗓️ **Calendar Views**: Monthly calendar data for frontend integration
- ✅ **RSVP System**: Attendee management with capacity limits
- 🏢 **Venue Management**: Location-based event organization
- 🏷️ **Categories & Tags**: Flexible event organization
- 🔍 **Search & Filter**: Full-text search and multi-criteria filtering
- 🔐 **Authentication**: JWT-based secure authentication
- 📱 **RESTful API**: Clean, well-documented API with OpenAPI/Swagger
- 🐳 **Dockerized**: Complete containerization for easy deployment
- ☁️ **Azure Ready**: Pre-configured for Azure App Service deployment

## Tech Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/) (Python 3.11+)
- **Database**: PostgreSQL 15 with SQLAlchemy 2.0 (async)
- **Migrations**: Alembic
- **Authentication**: JWT with python-jose
- **Testing**: pytest with async support
- **Linting**: black, isort, flake8, mypy
- **CI/CD**: GitHub Actions
- **Deployment**: Azure App Service + Docker

## Quick Start

### Prerequisites

- Python 3.11+
- Docker & Docker Compose
- PostgreSQL 15 (or use Docker)

### Local Development

1. **Clone the repository**
   
