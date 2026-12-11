# User Testing (Week 15)

Conducted by: Rafia Abrar
App version: deployed Streamlit app (https://pakautovaluate-xialworcios7d5brzm3grq.streamlit.app)

## Method

Three people outside the project team used the deployed app without any help. Each tester was given the same three tasks. No personal data is recorded here; testers are named T1 to T3.

Tasks:
1. Enter the details of a car and get its estimated price.
2. Enter an asking price and read the deal verdict.
3. Enter an invalid mileage (900,000 km) and read the message.

## Testers

| Tester | Background | Device | Date |
| --- | --- | --- | --- |
| T1 | University student | Laptop | 11 December 2026 |
| T2 | University student | Laptop | 11 December 2026 |
| T3 | Non-technical user (not a student) | Mobile phone | 11 December 2026 |

## Results

| Tester | Task 1 done without help? | Task 2 done without help? | Task 3 message understood? | Response time | Where they got stuck |
| --- | --- | --- | --- | --- | --- |
| T1 | Yes | Yes | Yes | about 2 seconds | Nowhere |
| T2 | Yes | Yes | Yes | about 2 seconds | Nowhere |
| T3 | Yes | Yes | Yes | about 2 seconds | Nowhere |

## Feedback

- **T1:** No problems reported; the error message was clear.
- **T2:** No problems reported.
- **T3:** No problems reported; the app worked on a mobile phone and was easy to use without a technical background.

## Response time

The team also measured the deployed app with a phone stopwatch, from pressing the estimate button until the estimate, segment and verdict were all shown, over five different cars. Every result appeared in under 3 seconds, and during user testing the result appeared in about 2 seconds for all three testers on both laptop and mobile. The goal was under 5 seconds, so it is met. The first load after the app has been idle is slower, because Streamlit Community Cloud puts the app to sleep; this start-up time is not part of the estimate time.

## Summary

- 3 of 3 testers finished all tasks without help (goal: at least 3) → **met**
- Response time: about 2 seconds for testers, under 3 seconds in the team's 5 tries (goal: under 5 seconds) → **met**
- The app worked on both laptop and mobile, and a non-technical tester used it without help.
- Most common problem: none reported.
- Change made after testing: none needed.
- Limitation: only three testers, two of them university students and only one non-technical user, so the results may not hold for all kinds of users.
