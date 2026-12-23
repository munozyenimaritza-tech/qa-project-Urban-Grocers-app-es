# Urban Grocers – API Testing

## Project Overview

This project focuses on automated API testing for the Urban Grocers application. The main objective is to validate the kit creation functionality by sending HTTP requests and verifying server responses under different input conditions.

The tests cover positive and negative scenarios to check how the API handles valid and invalid kit names.

## Technologies and Tools

- Python
- Pytest
- Requests
- REST API
- JSON
- HTTP methods and status codes
- PyCharm

## Testing Scope

The project includes 9 automated test scenarios for the kit creation endpoint.

### Positive Test Scenarios

- Create a kit with a single character.
- Create a kit with the maximum allowed length of 511 characters.
- Create a kit containing special characters.
- Create a kit with spaces between characters.
- Create a kit containing numbers.

### Negative Test Scenarios

- Attempt to create a kit with an empty name.
- Attempt to create a kit with 512 characters.
- Attempt to create a kit with an empty request body.
- Attempt to create a kit using a numeric value instead of a string.

## Test Implementation

The automated tests were developed using Python and Pytest.

The project includes helper functions to:

- Create a new user.
- Retrieve the authentication token.
- Build the request body dynamically.
- Send API requests.
- Validate HTTP response status codes.
- Verify the returned kit name.
- Check expected behavior for positive and negative scenarios.

## Project Structure

```text
qa-project-Urban-Grocers-app-es/
│
├── configuration.py
├── create_kit_name_kit_test.py
├── data.py
├── sender_stand_request.py
├── .gitignore
└── README.md
```

### File Description

- `configuration.py`: Stores the API base URL and endpoint paths.
- `create_kit_name_kit_test.py`: Contains the automated test cases and validation functions.
- `data.py`: Stores request headers and test data.
- `sender_stand_request.py`: Handles HTTP requests to the API.
- `.gitignore`: Defines files and folders excluded from version control.

## Installation and Requirements

Make sure Python is installed.

Install the required libraries:

```bash
pip install pytest requests
```

## Running the Tests

1. Clone or download this repository.
2. Open the project in PyCharm or your preferred IDE.
3. Make sure the API test environment configured in `configuration.py` is available.
4. Run the following command:

```bash
pytest create_kit_name_kit_test.py
```

**Note:** The API environment must be active and accessible for the tests to run successfully.

## Skills Demonstrated

- API testing and validation.
- Automated test case design.
- Positive and negative testing.
- HTTP request handling.
- Response status code validation.
- JSON data validation.
- Python programming.
- Pytest test automation.
- Test data management.
- Debugging and problem analysis.

## Author

**Yeni Maritza Muñoz Rodriguez**

QA Engineer Junior | Manual Testing | API Testing | Test Automation

[GitHub Profile](https://github.com/munozyenimaritza-tech)
