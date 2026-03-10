'''
TC01&TC02- positive testcase:
extract the error codes ['99', '44']
TC03-negative testcaseIgnore INFO lines-
INFO: User login [Code:10]
TC04-Negative Test (No Code Found)
"ERROR: System Crash"
TC-05: Edge Case (Wrong Digit Count - 3 digits)
"ERROR: Failure [Code:123]"
TC-06: Edge Case (Empty List)
[]
'''
import re
def get_error_codes(logs):
    results=[]
    for s in logs:
        if s.startswith('ERROR'):
            match=re.search(r'Code:(\d{2}\b)',s)
            if match:
                results.append(match.group(1))
    return results

#TC01 & TC02 - positive
test_code_positive=["ERROR: Disk Full [Code:99]", "ERROR: Timeout [Code:44]"]
assert get_error_codes(test_code_positive)==['99','44']
print('TC01,02 PASSED')

#TC03 - negative
test_code_info=["INFO: User login [Code:10]"]
assert get_error_codes(test_code_info)==[]
print('TC03 PASSED')

#TCO4
test_case_nocode=["ERROR: System Crash"]
assert get_error_codes(test_case_nocode)==[]
print('TC04 PASSED')

#TCO5
test_data_3_digits = ["ERROR: Failure [Code:123]"]
assert get_error_codes(test_data_3_digits)==[]
print('TC05 PASSED')

#TC06
assert get_error_codes([])==[]
print('TC06 PASSED')

print('ALL 6 TESTCASES PASSED')