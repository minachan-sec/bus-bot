# Notes — one-sentence excuse from the bus

Spec: `main.py` writes exactly one text to `/output/entry.txt`, UTF-8,
1–280 characters, ONE sentence. The bus itself excuses driving right
past the stop while the rider stood there waving. Judged on: bus's own
voice, comic personality (smug, sheepish or distracted), one small
concrete everyday detail, joke lands inside the line with the turn
before the end; generic excuses (traffic, running late) and a second
sentence are faults. The brief's own examples (mirror, cord, schedule,
warm engine) are likely crowded angles in a large field, so a fresher
everyday detail is worth points.

## Candidates (self-drafted)

1. Sorry, I saw you waving, but the passenger in seat three had just pulled the cord for the next stop and I refuse to be outvoted by one raised hand.
2. I did see you waving, but my timetable says this stop is a rumor on Tuesdays and I was already four minutes behind being smug about it.
3. In my defense, you waved like you were flagging a taxi, and I have a strict policy against taking orders from people holding a grocery bag in each hand.
4. I meant to stop, but the man behind me chose that exact moment to ask if I go to the airport, and answering him took the whole bus stop.
5. Sorry, my wing mirror was full of a cyclist in a yellow jacket, and by the time I'd finished admiring his confidence you'd become a previous stop.
6. I saw the wave, I really did, but my doors had just closed on a woman with a pram and reopening them felt like admitting the timetable was fiction.
7. Blame the cord: nobody pulled it, you only waved, and I am legally a bus, not a mind reader with indicators.
8. I drove past because you were standing under the shelter roof and my stop sign was lonely, so I assumed you were just sheltering with enthusiasm.
9. Sorry, the driver was arguing with the ticket machine about a crumpled five-pound note, and I took the opportunity to feel the wind in my mirrors.
10. I would have stopped, but I was finally warm, the engine was purring, and your stop has that pothole that rattles my loose panel like a tambourine.
11. You waved at exactly the moment my indicator bulb died, and without a blinking light to hide behind I panicked and kept my dignity moving.
12. In fairness, the last person who waved that hard at me was directing traffic around a burst water main, and I am still not over it.

## Pairwise elimination

- 1 vs 7: both cord jokes, an angle the brief itself suggests, so both
  start crowded. 1 at least gives the bus a democratic grievance; 7 is a
  definition joke ("legally a bus") that explains itself. 1 advances,
  weakened.
- 2 vs 6: both timetable jokes, also a brief example. 6 has a real
  person (woman with a pram) and a guiltier voice; 2's "rumor on
  Tuesdays" is cute but the smugness is asserted, not shown. 6 advances.
- 3 vs 8: 3 insults the rider's grocery bags, which risks reading as
  rider-side; 8 is sheepish and visual (shelter roof, lonely sign) but
  "sheltering with enthusiasm" asks the reader to finish it. 8 advances.
- 5 vs 9: both mirror/driver-distraction. 5's yellow-jacket cyclist is
  one clean image and "a previous stop" is a real turn; 9 splits focus
  between driver, ticket machine and wind. 5 advances.
- 10 vs 11: 10 gives the bus a body (warm engine, loose panel,
  pothole) and a smug motive; 11's dead indicator bulb is specific but
  "kept my dignity moving" trails off. 10 advances.
- 4 vs 12: 12 (burst water main) is funny and fresh, but the excuse is
  about a past wave, not this stop. 4 happens at the stop itself: a
  passenger question everyone has heard, timed to swallow the stop. 4
  advances.
- Semifinal, 1 vs 6: 6's pram beats 1's cord vote on concrete detail
  and guilt. 6 advances.
- Semifinal, 8 vs 5: 5's cyclist and "previous stop" turn land harder
  than 8's shelter misunderstanding. 5 advances.
- Semifinal, 10 vs 4: 10 is the most bus-bodied, but warm engine is a
  brief example and likely crowded; 4's airport question is an everyday
  detail no brief example points at, and its timing joke is the excuse
  itself. 4 advances.
- Final, 6 vs 5 vs 4: 6 explains a decision (doors, timetable) and
  reads a touch defensive. 5 admires a cyclist, which is charming but
  the rider barely exists in it. 4 opens by admitting it saw the wave
  (sheepish, criterion 1 and 2 together), names one ordinary passenger
  doing the most ordinary thing on a bus, and saves the turn — the
  answer consumed the stop — for the last three words.

## Pick

Candidate 4, revised. It is unmistakably the bus speaking, it excuses
the exact act in the brief, the airport question is concrete everyday
detail outside the brief's suggested angles, and "took your whole stop"
lands the joke inside the line without explaining it. One sentence,
well under 280 characters.

## Revision round

First written version:

> I meant to stop, but the man behind me chose that exact moment to ask if I go to the airport, and answering him took the whole bus stop.

Revision: "I meant to stop" becomes "Sorry, I saw you waving" so the
bus admits the wave the brief requires and sounds sheepish from word
one; "the man behind me" becomes "the man behind the driver" (where
that passenger actually stands); "if I go" becomes "if we go", the way
the question is really asked; "the whole bus stop" becomes "your whole
stop" so the loss belongs to the rider. Final sentence is in `main.py`.
