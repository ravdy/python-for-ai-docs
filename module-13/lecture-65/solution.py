from ops import report
logs = "INFO ready\\nERROR disk full\\nERROR disk full"
print(len(report(logs)["evidence"]))
