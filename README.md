Description
Coursework for SCCM4910, extending the work completed in labs on a calculator software

Acceptance Criteria
Extension must be able to call original calculator functions
Extension must not break when dividing a value by 0
Extension must include automation scripts
Extension must have a Docker configuration

Reused Lab Files
calculator.py
test_calculator.py
ci.yml

Hook Installation Instructions
- In the calculator directory run the following commands
cd .git/hooks
nano pre-commit
- Then inside of this pre-commit folder, type the following
./scripts/check.sh
- The hook file is now set up, exit nano by doing Ctrl O, Enter, Ctrl X. Return to the calculator folder by running 'cd ..' twice
