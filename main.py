# SPDX-License-Identifier: MIT
"""Write the First $1,000 Playbook plan to /output/entry.txt.

Deterministic, offline, stdlib only: the plan is a fixed string, so both
grader runs produce byte-identical output.
"""

import os

PLAN = (
    "Day 1: pick one niche - dentists in your city. Your agent pulls 200 clinics "
    "from Google Maps, flags the 80 with no online booking or slow replies, and "
    "writes each a 3-line email naming a missed booking. Day 2: the agent sends "
    "100 emails offering a $250 AI receptionist: answers calls, books appointments, "
    "replies in 60 seconds, live in 48 hours. Days 3-4: the agent answers every "
    "reply in minutes, books 15-minute demo calls, and closes with a Stripe payment "
    "link, 50% upfront. Allow for misses: expect 10 replies, 5 closes: 5 x $250 = $1,250. Days 5-7: "
    "the agent builds each setup from one template - same script, the clinic's hours "
    "and services swapped in - and flips it live. Cost to start: $0, free agent, "
    "Gmail and Stripe. After Stripe's 2.9% fee, $1,214 lands in your bank within "
    "2 days. First action today: tell your agent: 'list 200 dentists in my city "
    "with no online booking.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
