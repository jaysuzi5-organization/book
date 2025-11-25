# Documentation for book
### fastAPI: book api


This application has two generic endpoints:

| Method | URL Pattern           | Description             |
|--------|-----------------------|--------------------|
| GET    | /api/v1/book/info         | Basic description of the application and container     |
| GET    | /api/v1/book/health    | Health check endpoint     |



## CRUD Endpoints:
| Method | URL Pattern           | Description             | Example             |
|--------|-----------------------|--------------------|---------------------|
| GET    | /api/v1/book         | List all book     | /api/v1/book       |
| GET    | /api/v1/book/{id}    | Get book by ID     | /api/v1/book/42    |
| POST   | /api/v1/book         | Create new book    | /api/v1/book       |
| PUT    | /api/v1/book/{id}    | Update book (full) | /api/v1/book/42    |
| PATCH  | /api/v1/book/{id}    | Update book (partial) | /api/v1/book/42 |
| DELETE | /api/v1/book/{id}    | Delete book        | /api/v1/book/42    |


### Access the info endpoint
http://home.dev.com/api/v1/book/info

### View test page
http://home.dev.com/book/test/book.html

### Swagger:
http://home.dev.com/api/v1/book/docs