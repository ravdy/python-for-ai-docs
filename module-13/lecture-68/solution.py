from ops import report
cases = ["ERROR timeout", "INFO ok", "ERROR mystery"]
for case in cases:
    print(report(case)["source"] == "unresolved")
