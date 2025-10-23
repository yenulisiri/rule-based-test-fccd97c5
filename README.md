# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers, return and store the sum (FR-001).",
      "The system shall perform subtraction of two floating-point numbers, return and store the difference (FR-002).",
      "The system shall perform multiplication of two floating-point numbers, return and store the product (FR-003).",
      "The system shall perform division of two floating-point numbers, return and store the quotient, raising ValueError when dividing by zero (FR-004).",
      "The system shall maintain the current calculation result, storing the result of the last performed operation and providing a method to retrieve it (FR-005).",
      "The system shall provide functionality to reset the calculator state by setting the stored result to 0.0 upon user selection of clear option (FR-006).",
      "The system shall display a menu with available operations (Addition, Subtraction, Multiplication, Division, Clear, Exit) and the current result (FR-007).",
      "The system shall handle user menu selection (accepting choices 1-6) and floating-point number input, validating input format and handling invalid entries (FR-008).",
      "The system shall execute selected operations (getting two numbers, performing, displaying result in 'num1 operator num2 = result' format) (FR-009).",
      "The system shall manage application startup (display welcome message, enter main loop) and termination (gracefully exit with goodbye message when exit selected, continuously display menu until exit) (FR-010)."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second (Performance).",
      "Application shall not exceed 50MB of RAM (Performance).",
      "Application shall start within 3 seconds (Performance).",
      "System shall handle all input errors gracefully without crashing (Reliability).",
      "Arithmetic operations shall maintain floating-point precision (Reliability).",
      "System shall continue operation after handling errors (Reliability).",
      "Menu options shall be clearly labeled and numbered (Usability).",
      "System shall provide immediate feedback for all user actions (Usability).",
      "Error messages shall be clear and informative (Usability).",
      "Users shall be able to return to main menu after each operation (Usability).",
      "Application shall follow object-oriented design principles (Maintainability).",
      "Business logic shall be separated from user interface (Maintainability).",
      "Code shall include appropriate comments and documentation (Maintainability)."
    ],
    "constraints": [
      "Application limited to basic arithmetic operations.",
      "No support for complex mathematical functions.",
      "Single-user application (no concurrent usage).",
      "No data persistence between application sessions.",
      "Limited to floating-point number precision."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float): float",
          "subtract(a: float, b: float): float",
          "multiply(a: float, b: float): float",
          "divide(a: float, b: float): float",
          "getResult(): float",
          "clear(): void"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start(): void",
          "showMenu(): void",
          "getNumberInput(prompt: str): float",
          "performCalculation(choice: str): void"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "aggregation",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "boundary"
        },
        {
          "name": "Calculator",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "starts application"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "User",
          "message": "display welcome message"
        },
        {
          "order": 3,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "getResult()"
        },
        {
          "order": 4,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "returns current result (0.0 initially)"
        },
        {
          "order": 5,
          "from": "CalculatorUI",
          "to": "User",
          "message": "display main menu and current result"
        },
        {
          "order": 6,
          "from": "User",
          "to": "CalculatorUI",
          "message": "selects '1' (Addition)"
        },
        {
          "order": 7,
          "from": "CalculatorUI",
          "to": "User",
          "message": "prompt for first number"
        },
        {
          "order": 8,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enters '10.5'"
        },
        {
          "order": 9,
          "from": "CalculatorUI",
          "to": "User",
          "message": "prompt for second number"
        },
        {
          "order": 10,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enters '5.5'"
        },
        {
          "order": 11,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(10.5, 5.5)"
        },
        {
          "order": 12,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "returns 16.0"
        },
        {
          "order": 13,
          "from": "CalculatorUI",
          "to": "User",
          "message": "display '10.5 + 5.5 = 16.0'"
        },
        {
          "order": 14,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "getResult()"
        },
        {
          "order": 15,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "returns 16.0"
        },
        {
          "order": 16,
          "from": "CalculatorUI",
          "to": "User",
          "message": "display main menu and current result (16.0)"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "End User",
          "alias": "A1"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Perform Addition",
            "alias": "UC1"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC2"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC3"
          },
          {
            "name": "Perform Division",
            "alias": "UC4"
          },
          {
            "name": "Clear Calculator State",
            "alias": "UC5"
          },
          {
            "name": "Exit Application",
            "alias": "UC6"
          }
        ]
      },
      "associations": [
        {
          "from": "A1",
          "to": "UC1"
        },
        {
          "from": "A1",
          "to": "UC2"
        },
        {
          "from": "A1",
          "to": "UC3"
        },
        {
          "from": "A1",
          "to": "UC4"
        },
        {
          "from": "A1",
          "to": "UC5"
        },
        {
          "from": "A1",
          "to": "UC6"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-fccd97c5/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-fccd97c5/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
