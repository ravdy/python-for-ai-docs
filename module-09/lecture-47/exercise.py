# TODO: Accept only High or Low. Missing fields must fail.
# Replace the placeholder in the code below.
def valid(data):
    return ...

for item in ({"severity": "High"}, {"severity": "Maybe"}, {}):
    print(valid(item))
