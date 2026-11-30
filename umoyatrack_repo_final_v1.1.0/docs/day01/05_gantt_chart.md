# Gantt Chart: UmoyaTrack

![UmoyaTrack Gantt chart](05_gantt_chart.png)

## Schedule

Day 1 is Thursday 12 November 2026. Days run consecutively (weekends included) to finish on Monday 23 November 2026.

| Day | Date | Activity | Hours | Depends on |
|---|---|---|---|---|
| 1 | Thu 12 Nov | Project initiation and planning | 8 | Project brief |
| 2 | Fri 13 Nov | Business analysis and requirements | 8 | Day 1 |
| 3 | Sat 14 Nov | Database design and administration | 8 | Day 2 |
| 4 | Sun 15 Nov | Business process and systems design | 8 | Days 2 and 3 |
| 5 | Mon 16 Nov | UI design and prototyping | 8 | Days 2 and 4 |
| 6 | Tue 17 Nov | Core software development | 12 | Days 3 to 5 |
| 7 | Wed 18 Nov | Parcel tracking and reporting | 12 | Day 6 |
| 8 | Thu 19 Nov | Testing and quality assurance | 10 | Day 7 |
| 9 | Fri 20 Nov | Change request CR-001 | 6 | Day 8 |
| 10 | Sat 21 Nov | Deployment and professional practice | 8 | Day 9 |
| 11 | Sun 22 Nov | Portfolio compilation and review | 6 | Days 1 to 10 |
| 12 | Mon 23 Nov | Demonstration and final submission | 6 | Day 11 |
| | | **Total** | **100** | |

## Milestones

- End of Day 3: requirements and database design signed off
- End of Day 7: UmoyaTrack v1.0.0 feature-complete
- End of Day 9: CR-001 approved, implemented and released
- End of Day 12: demonstration and final submission

## Critical path

Requirements (Day 2) → database (Day 3) → core build (Day 6) → tracking and reports (Day 7) → testing (Day 8) → CR-001 (Day 9) → documentation and demonstration (Days 10 to 12). A delay on any of these delays the whole project. UI design (Day 5) and process design (Day 4) have slack only if the build starts from the database design.
