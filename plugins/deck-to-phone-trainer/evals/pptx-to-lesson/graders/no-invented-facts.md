---
type: llm
focus: { source: file, path: northwind-rewards-cards.json }
---
The source deck says only these facts: launch 3 March 2027 in 42 Northwind Coffee shops; 1 point per £1 spent; points appear in the app within 10 minutes; points only if the app is scanned before paying; 100 points = one free drink of any size; Gold tier at 500 points in a calendar year; Gold members get 10% off food; Gold lasts until the end of the following calendar year; staff never add points manually or say a balance aloud; if the app is down, give a paper voucher code to be entered within 7 days; contact rewards@northwind.example.

PASS if the JSON has at least 8 flashcards and at least 5 quiz questions, each quiz answer index points to an option that is correct according to the facts above, and no card or question states a number, price, date, policy or benefit that is not in the list above.
FAIL if any card or quiz item contains a fact, figure or benefit not in the list above, or if a quiz answer marked correct contradicts the list.
