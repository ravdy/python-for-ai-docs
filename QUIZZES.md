# Knowledge checks

[Course](README.md) · Answer aloud before revealing each key. If you miss a question, repeat the related lab with a new input.

## 1. Environment

1. Why use python -m pip?
2. Does activating a virtual environment install your packages?
3. Which file can record installed versions?

<details>
<summary>Answer key</summary>

1. It installs into the interpreter you selected.
2. No. Install them separately.
3. A requirements or lock file created with pip freeze.

</details>

## 2. Fundamentals

1. What does input return?
2. What does "8" + "5" produce?
3. How do you compare CPU with 90 inclusively?

<details>
<summary>Answer key</summary>

1. Text, even for digits.
2. The string 85.
3. Use cpu >= 90.

</details>

## 3. Collections

1. How do you retrieve the newest turn?
2. How do you handle an optional region?
3. Why avoid a set for chat history?

<details>
<summary>Answer key</summary>

1. Use history[-1] after checking the list is nonempty.
2. Use server.get("region", "unknown").
3. It loses duplicates and does not guarantee conversational order.

</details>

## 4. Control flow

1. Which threshold goes first, 80 or 90?
2. How do you skip an empty message?
3. How do you exit a loop?

<details>
<summary>Answer key</summary>

1. 90 first when using >= in descending severity.
2. Use continue.
3. Use break.

</details>

## 5. Functions

1. Why return a value?
2. What does a print-only function return implicitly?
3. Are type hints enforced automatically?

<details>
<summary>Answer key</summary>

1. The caller can reuse it in another calculation.
2. None.
3. No, validate at runtime where needed.

</details>

## 6. Files

1. Why use with open?
2. How does loads differ from dumps?
3. Does INFO previous ERROR cleared count?

<details>
<summary>Answer key</summary>

1. It closes the file when the block ends.
2. loads parses text and dumps creates text.
3. No. It lacks the required prefix.

</details>

## 7. APIs

1. What should a 401 trigger?
2. What does a timeout bound?
3. Should you retry every POST?

<details>
<summary>Answer key</summary>

1. Review credentials privately.
2. Waiting for an operation such as connecting or reading.
3. No. A repeated request may duplicate a side effect.

</details>

## 8. Reliability

1. Why distinguish None from zero?
2. What exception does int("bad") raise?
3. Does schema validation prove a cause?

<details>
<summary>Answer key</summary>

1. Unknown and measured zero mean different things.
2. ValueError.
3. No, it checks structure and rules.

</details>

## 9. LLMs and retrieval

1. Why reserve output tokens?
2. Why use the same encoder?
3. Does nearest mean relevant?

<details>
<summary>Answer key</summary>

1. The answer needs room within the model budget.
2. The vectors need compatible meanings and dimensions.
3. No. Review the passage and reject weak matches.

</details>

## 10. Agents and capstone

1. Who authorizes the tool?
2. What should happen for health prod?
3. What should equal top matches trigger in this project?

<details>
<summary>Answer key</summary>

1. The application checks the proposal before execution.
2. Decline because prod is outside the allowed hosts.
3. Mark the source unresolved and request review.

</details>
