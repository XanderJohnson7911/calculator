"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
	operation = operation.strip()
#	a_text = float(a_text.strip())
#	b_text = float(b_text.strip())
	if operation=="add":
		try:
			a_text = float(a_text.strip())
			b_text = float(b_text.strip())		
			return ("OK", add(a_text, b_text), "")
		except:
			return ("ERROR", "", "INVALID_NUMBER")
	elif operation=="subtract":
		try:
			a_text = float(a_text.strip())
			b_text = float(b_text.strip())
			return ("OK", subtract(a_text, b_text), "")
		except:
			return ("ERROR", "", "INVALID_NUMBER")
	elif operation=="multiply":
		try:
			a_text = float(a_text.strip())
			b_text = float(b_text.strip())		
			return ("OK", multiply(a_text, b_text), "")
		except:
			return ("ERROR", "", "INVALID_NUMBER")
	elif operation=="divide":
		try:
			a_text = float(a_text.strip())
			b_text = float(b_text.strip())
			if b_text == 0:
				return ("ERROR", "", "DIVISION_BY_ZERO")
			return ("OK", divide(a_text, b_text), "")
		except:
			return ("ERROR", "", "INVALID_NUMBER")
	else:
		return ("ERROR", "", "UNKNOWN_OPERATION")
"""Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
#	raise NotImplementedError("Complete process_calculation for the coursework")

