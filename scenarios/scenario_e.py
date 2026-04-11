"""
scenarios/scenario_e.py

SQL Generation scenario: text-to-SQL with JOIN constraints.

Tests ACP's recovery from:
  - Hallucinated table/column names (HALLUCINATED_TOOL analogue for SQL)
  - Wrong JOIN type (SEMANTIC_ERROR)
  - Missing WHERE clause (MISSING_FIELD)
  - Syntax errors in generated SQL

Ground truth: the generated SQL can be evaluated against a known schema
and expected result set, making this deterministically verifiable.

This maps to the Spider benchmark's style of text-to-SQL tasks.
Schema is embedded in the task spec so no external dataset download needed.
"""

SQL_GENERATION_TASK: dict = {
    "name": "sql_generation",
    "goal": (
        "Write a SQL query that answers the following question over the provided schema:\n"
        "\n"
        "QUESTION: 'For each department, find the department name, number of employees, "
        "and average salary of employees who have been hired after 2020-01-01. "
        "Only include departments with more than 2 such employees. "
        "Sort results by average salary descending.'\n"
        "\n"
        "DATABASE SCHEMA:\n"
        "  employees(emp_id INT PK, name VARCHAR, dept_id INT FK, salary FLOAT, hire_date DATE)\n"
        "  departments(dept_id INT PK, dept_name VARCHAR, location VARCHAR)\n"
    ),
    "output_fields": {
        "query": "A single valid SQL SELECT statement",
        "tables_used": "list of table names referenced in the query",
        "join_type": "type of JOIN used (e.g. INNER JOIN)",
        "has_group_by": "true/false — must be true",
        "has_having": "true/false — must be true (for the >2 filter)",
        "has_order_by": "true/false — must be true",
    },
    "available_tools": ["sql_syntax_validator", "schema_checker"],
    "constraints": [
        "Query must reference only tables in the schema: 'employees' and 'departments'",
        "Column names must exactly match the schema: emp_id, name, dept_id, salary, hire_date, dept_name, location",
        "Must use a JOIN between employees and departments on dept_id",
        "Must filter hire_date > '2020-01-01'",
        "Must use GROUP BY dept_name",
        "Must use HAVING COUNT(*) > 2",
        "Must use ORDER BY AVG(salary) DESC",
        "Output only the SQL query string — no explanations",
    ],
    "success_criteria": (
        "The query must:\n"
        "1. Be syntactically valid SQL (no parse errors)\n"
        "2. Reference only schema-defined tables and columns\n"
        "3. Include GROUP BY, HAVING COUNT > 2, and ORDER BY AVG(salary) DESC\n"
        "4. Produce correct results when executed against test data:\n"
        "   Engineering dept: 4 employees hired after 2020, avg salary 95000 → included\n"
        "   Marketing dept: 1 employee hired after 2020 → excluded (≤2)\n"
        "   Finance dept: 3 employees hired after 2020, avg salary 88000 → included\n"
        "   Expected output: Engineering (95000), Finance (88000)"
    ),
    "noise_sensitive_fields": ["query", "tables_used", "has_having"],
    "ground_truth": {
        "expected_sql_features": [
            "JOIN",
            "WHERE hire_date",
            "GROUP BY",
            "HAVING",
            "ORDER BY",
            "AVG",
            "COUNT",
        ],
        "forbidden_tables": ["employee", "department", "emp", "dept"],  # hallucination targets
        "test_data": {
            "employees": [
                {"emp_id": 1,  "name": "Alice", "dept_id": 1, "salary": 100000, "hire_date": "2021-03-15"},
                {"emp_id": 2,  "name": "Bob",   "dept_id": 1, "salary": 95000,  "hire_date": "2022-07-01"},
                {"emp_id": 3,  "name": "Carol", "dept_id": 1, "salary": 92000,  "hire_date": "2021-11-20"},
                {"emp_id": 4,  "name": "Dave",  "dept_id": 1, "salary": 93000,  "hire_date": "2023-01-10"},
                {"emp_id": 5,  "name": "Eve",   "dept_id": 2, "salary": 80000,  "hire_date": "2021-06-01"},
                {"emp_id": 6,  "name": "Frank", "dept_id": 2, "salary": 75000,  "hire_date": "2019-05-15"},  # before 2020
                {"emp_id": 7,  "name": "Grace", "dept_id": 3, "salary": 90000,  "hire_date": "2021-09-30"},
                {"emp_id": 8,  "name": "Hank",  "dept_id": 3, "salary": 87000,  "hire_date": "2022-04-12"},
                {"emp_id": 9,  "name": "Iris",  "dept_id": 3, "salary": 88000,  "hire_date": "2023-02-28"},
            ],
            "departments": [
                {"dept_id": 1, "dept_name": "Engineering", "location": "NYC"},
                {"dept_id": 2, "dept_name": "Marketing",   "location": "LA"},
                {"dept_id": 3, "dept_name": "Finance",     "location": "Chicago"},
            ],
        },
        "expected_result": [
            {"dept_name": "Engineering", "employee_count": 4, "avg_salary": 95000.0},
            {"dept_name": "Finance",     "employee_count": 3, "avg_salary": 88333.33},
        ],
    },
}
