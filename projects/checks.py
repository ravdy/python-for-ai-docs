from ops import report, agent, dispatch, errors

assert errors("INFO ERROR cleared\nERROR a\nERROR a") == ["ERROR a"]
for symptom, expected in [("disk", "disk.md"), ("timeout", "network.md"),
                          ("registry", "image.md"), ("disk timeout", "unresolved"),
                          ("unknown", "unresolved")]:
    assert report("ERROR " + symptom)["source"] == expected
assert report("INFO disk")["source"] == "unresolved"
assert "95%" in agent("health db")
for q in ["health prod", "restart api"]:
    assert agent(q) == "No authorized tool call."
try:
    dispatch({"name": "health", "arguments": {"host": "api", "extra": 1}})
except ValueError:
    pass
else:
    raise AssertionError("Unexpected argument accepted")
print("11 checks passed")
