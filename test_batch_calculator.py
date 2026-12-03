#Inputs - "subtract" "10" "5"
#Outputs - "OK" "5" ""
import pytest
from batch_calculator import process_calculation

def test_subtract():
	assert process_calculation("subtract","10","5") == ("OK", 5.0, "")
