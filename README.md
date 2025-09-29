# Package Measurement Conversion API

A Python Flask API that converts encoded measurement strings into a list of integer values. The application persists history in MySQL, logs activity to console and rotating files, and is containerized using Docker.

## Features
- Convert measurement strings to numeric lists
- Custom port support
- History persistence in MySQL
- History retrieval endpoint
- Logging with 7-day rotation
- Dockerized deployment

## Setup & Installation

### Prerequisites
- Docker & Docker Compose
- Git

```bash
git clone <repository_url>
cd <repository_name>
```

## Encoding Logic

### Character Mapping
- Letters `'a'` through `'z'` map to values `1` through `26`.
- The underscore `'_'` maps to `0`.

### Parsing Rules
1. **First character** = count (determines how many numbers to sum in this package).
2. **Package values**:
   - A sequence of `'z'` characters cannot stand alone and must take the next character as part of the package.
   - Each `'z'` adds `26`.
   - The first non-`'z'` character after the sequence adds its value and completes the package.
3. **Special cases**:
   - If the count is `0`, append `0` to the result.
   - If `'_'` is at the end of the string as a count, append `0`. If `'_'` is at the end as a value, sum it with the current package.

### Example
Input: `zdaaaaaaaabaaaaaaaabaaaaaaaabbaa`
- First package count = `'z'` (26) + `'d'` (4) = `30`
- Sum values for this package: `a×8 + b + a×8 + b + a×8 + b×2 + a×2`
- Output: `[34]`

## Running the Application

To run the application, use the following command:

```bash
docker-compose up
```

This will start the Flask API, MySQL database, and any other services defined in the `docker-compose.yml` file.

## API Endpoints

The API provides the following endpoints:

- `POST /convert`: Convert a measurement string.
- `GET /history`: Retrieve conversion history.

## Example Test Cases

### Conversion Request
- **Input**: `zdaaaaaaaabaaaaaaaabaaaaaaaabbaa`
- **Expected Output**: `[34]`

### History Retrieval
- **Request**: `GET /history`
- **Expected Response**: `[{ "id": 1, "input": "zdaaaaaaaa", "output": "[34]", "timestamp": "2023-10-05T14:48:00Z" }]`

## Project Structure

```
/project-root
|--app.py                  # Application source code       
|-- converter.py      # Conversion logic
|-- test.py                 # Unit and integration tests
|-- docker-compose.yml     # Docker Compose configuration
|-- Dockerfile             # Dockerfile for building the 
|-- README.md             # Project documentation
|--app.log
```


### to run the app

docker-compose up --build

API endpoint للتحويل:
http://localhost:8080/convert-measurements?input=abbcc

API endpoint للتاريخ:
http://localhost:8080/history