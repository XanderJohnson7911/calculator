import pytest
from batch_calculator import process_calculation

def test_add():
	assert process_calculation("add", "7", "18") == ("OK", 25.0, "")
def test_subtract():
	assert process_calculation("subtract","10","5") == ("OK", 5.0, "")
def test_multiply():
	assert process_calculation("multiply", "4", "8") == ("OK", 32.0, "")
def test_divide():
	assert process_calculation("divide", "8", "2") == ("OK", 4.0, "")
def test_negative():
	assert process_calculation("add", "2", "-1") == ("OK", 1.0, "")
	assert process_calculation("divide", "6", "-2") == ("OK", -3.0, "")
def test_decimals():
	assert process_calculation("subtract", "4.6", "2.5") == ("OK", pytest.approx(2.1), "")
	assert process_calculation("multiply", "2", "2.75") == ("OK", 5.5, "")
	assert process_calculation("divide", "7", "2") == ("OK", 3.5, "")
def test_whitespace():
	assert process_calculation(" add ", "  10", "4  ") == ("OK", 14.0, "")
def test_division_by_zero():
	assert process_calculation("divide", "10", "0") == ("ERROR", "", "DIVISION_BY_ZERO")
	assert process_calculation("divide", "0", "10") == ("OK", 0.0, "")
def test_invalid_numbers():
	assert process_calculation("divide", "numeric value", "6") == ("ERROR", "", "INVALID_NUMBER")
	assert process_calculation("multiply", "5", "seven") == ("ERROR", "", "INVALID_NUMBER")
	assert process_calculation("add", "four", "two") == ("ERROR", "", "INVALID_NUMBER")
def test_unknown_operation():
	assert process_calculation("division","10","2") == ("ERROR", "", "UNKNOWN_OPERATION")
def test_error_priority():
	assert process_calculation("div","number","5") == ("ERROR", "", "UNKNOWN_OPERATION")
	assert process_calculation("divide","number","0") == ("ERROR", "", "INVALID_NUMBER")
