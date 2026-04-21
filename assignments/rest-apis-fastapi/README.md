# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Students will learn to build REST APIs using the FastAPI framework. This assignment covers creating endpoints, handling HTTP requests and responses, using Pydantic models for data validation, and implementing basic CRUD operations.

## 📝 Tasks

### 🛠️ Basic API Endpoints

#### Description
Create a basic FastAPI application with GET and POST endpoints for managing a simple resource (e.g., a list of items or tasks).

#### Requirements
Completed program should:

- Have a GET endpoint that returns a list of items
- Have a POST endpoint that accepts JSON data and adds a new item
- Use Pydantic models for request/response validation
- Return appropriate HTTP status codes
- Include basic error handling


### 🛠️ Advanced API Features

#### Description
Extend the API with path parameters, query parameters, and response models.

#### Requirements
Completed program should:

- Include path parameters in endpoints (e.g., /items/{item_id})
- Support query parameters for filtering or pagination
- Use response models to control the data returned
- Implement at least one PUT and DELETE endpoint
- Handle cases where requested resources don't exist
