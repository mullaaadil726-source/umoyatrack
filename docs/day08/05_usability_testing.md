# Usability Testing: Plan, Script and Results

| Field | Detail |
|---|---|
| Author | Aadil Mulla |
| Date | Thursday 19 November 2026 (Day 8) |
| Application tested | UmoyaTrack running locally (`python run.py`), Chrome on a PC and on a phone |

## 1. Part A: Task counts measured on the application (done)

These are counts taken by walking through the finished application; they are **not** user results.

| Task | Steps in the application | Target | Result |
|---|---|---|---|
| Driver marks a parcel delivered | Open the parcel in the list, tap Delivered (2 taps after login; 3 counting the list screen) | At most 3 (NFR-05) | Met |
| Customer tracks a parcel | Type the number, press Track (2 actions) | No login | Met |
| Clerk captures a waybill | Fill 10 fields, Calculate fee, Save (one page, 2 button presses) | Under 3 minutes (charter) | To be timed with a real user in Part B |

## 2. Part B: Test with real users (to be completed by the student)

**Participants:** 3 or 4 people (classmates, family or colleagues) who have not seen the system. Tell them it is a simulated college project, record only first names or initials, and get their agreement.

**Tasks (read aloud, one at a time):**
1. *Clerk task:* "A customer, Thekwini Craft Collective, brings a 5 kg parcel for Johannesburg, regional service is not needed, send it National Economy, 40 x 30 x 20 cm. Record it and tell me the waybill number and the fee."
2. *Driver task (on a phone):* "You are driver Zanele. Find parcel UMY-000008 and record that the delivery failed."
3. *Customer task:* "Find out where parcel UMY-000004 is."
4. *Admin task:* "Find how much revenue the company made from Ocean View Books in November 2026."

**Measures:** time in seconds, number of mistakes or hints, finished yes or no, and a rating of 1 (very hard) to 5 (very easy). Then ask: "What was confusing?" and "What would you change?"

**Results sheet (fill in during the test):**

| Participant | Task 1 time / errors | Task 2 time / errors | Task 3 time / errors | Task 4 time / errors | Rating (1 to 5) | Comments |
|---|---|---|---|---|---|---|
| P1 | | | | | | |
| P2 | | | | | | |
| P3 | | | | | | |

**Summary to write after the test (3 to 5 lines):** average time per task, tasks not finished, the top two problems, and one change you will make. Add it below this line.

> Summary: _write here after the test_

## 3. Pass criteria

At least 80% of the tasks finished without help, an average rating of 4 or more, and the clerk task finished in under 3 minutes.

## 4. Honest note

No user results are reported in this document because none have been collected yet. Part B must be done with real people before this evidence is submitted; made-up results would be dishonest and would break the college's code of conduct.
