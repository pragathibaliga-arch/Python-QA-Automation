Project Overview
A robust Python-based module designed to handle e-commerce pricing logic. This engine applies percentage-based discounts while ensuring data integrity through Defensive Programming and Boundary Value Analysis.

Key Technical Features
Dynamic Pricing Logic: Replaces hard-coded if/else conditions with a clean, flexible mathematical formula for any discount percentage.

Boundary Value Testing: Enforces strict logical constraints (0% to 100%) to prevent invalid pricing states.

Automated Validation: Includes a dedicated test suite using assert statements to verify pricing accuracy for all edge cases.

How to Run Tests
Ensure Python 3.x is installed.

Run the validation suite to confirm all calculations:

Bash
python Discount Engine.py