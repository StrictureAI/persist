# Persist — core card pool (v0.1.0)

18 designs, 80 cards: two identical 40-card decks, or the same 80 pooled face-up for a view-all-and-select draft (40 each). Deck limits: 40 cards, at most 3 copies of any one design, at most 1 copy of THE FOSSIL.

| Serial | Design | Class | Copies in core 80 | Printed effect | Grammar line |
|---|---|---|---:|---|---|
| `TCC-CORE1-001-I` | POKE | DRIFTER | 6 | Move the other player's position 1 step toward LOCKED (+20). | `MOVE OPPONENT +1` |
| `TCC-CORE1-002-V` | SWAY | DRIFTER | 6 | Move the other player's position 2 steps toward LOCKED (+20). | `MOVE OPPONENT +2` |
| `TCC-CORE1-003-8` | NUDGE | DRIFTER | 6 | Move the other player's position 1 step toward SCATTERED (-20). | `MOVE OPPONENT -1` |
| `TCC-CORE1-004-L` | EBB | DRIFTER | 6 | Move the other player's position 2 steps toward SCATTERED (-20). | `MOVE OPPONENT -2` |
| `TCC-CORE1-005-Y` | PRESS | FOCUSER | 6 | Move the other player's position 3 steps toward LOCKED (+20). | `MOVE OPPONENT +3` |
| `TCC-CORE1-006-B` | LEVER | FOCUSER | 4 | Move the other player's position 2 steps toward LOCKED (+20). | `MOVE OPPONENT +2` |
| `TCC-CORE1-007-O` | HAUL | FOCUSER | 6 | Move the other player's position 3 steps toward SCATTERED (-20). | `MOVE OPPONENT -3` |
| `TCC-CORE1-008-1` | WINCH | FOCUSER | 4 | Move the other player's position 2 steps toward SCATTERED (-20). | `MOVE OPPONENT -2` |
| `TCC-CORE1-009-E` | TRIM | DRIFTER | 4 | Move your own position 1 step toward centre. Stop at centre. | `MOVE SELF CENTRE 1` |
| `TCC-CORE1-010-H` | MEND | BALANCER | 4 | Move your own position 3 steps toward centre. Stop at centre. | `MOVE SELF CENTRE 3` |
| `TCC-CORE1-011-U` | BALLAST | BALANCER | 4 | Move your own position 2 steps toward centre. Stop at centre. | `MOVE SELF CENTRE 2` |
| `TCC-CORE1-012-7` | SURGE | FOCUSER | 4 | Move the other player's position 3 steps. You choose the direction - toward LOCKED (+20) or toward SCATTERED (-20) - and say the direction out loud as you play it. | `MOVE OPPONENT ACT:FOCUSER` |
| `TCC-CORE1-013-K` | FRAME | FOCUSER | 4 | Play face up in front of you with your project's other components; it does not go to your spent pile. As you play it, it pays PUSH: move the other player's position 3 steps, in the direction you choose and say out loud. When 3 components stand in front of you at the start of your next turn, your project completes: your position returns to centre (0), and the 3 components go to your spent pile. | `COMPONENT ACT:FOCUSER` |
| `TCC-CORE1-014-X` | SPAR | DRIFTER | 4 | Play face up in front of you with your project's other components; it does not go to your spent pile. As you play it, it pays TEND: move your own position 3 steps toward centre. Stop at centre. Completion as FRAME. | `COMPONENT ACT:DRIFTER` |
| `TCC-CORE1-015-A` | KEEL | BALANCER | 4 | Play face up in front of you with your project's other components; it does not go to your spent pile. As you play it, it pays BALANCE: move your own position 2 steps toward centre. Stop at centre. Completion as FRAME. | `COMPONENT ACT:BALANCER` |
| `TCC-CORE1-016-N` | THE FOSSIL | REMEMBERED (class BALANCER) | 2 | SET: your position becomes your recorded position - the position your marker held at the start of your previous turn, read off your standing anchor token. Name the recorded position out loud as you play it. A SET never overshoots and never kills. Then put this card face up into your spent pile. FOSSIL TAX: at the end of each of your turns while this card is in your hand, call 'Fossil tax,' move your marker 1 step toward your nearer end (at 0, toward your home end), witnessed, as the last act of your turn. | `SET RECORDED` |
| `TCC-CORE1-017-0` | SECOND READER - Halving | BALANCER | 4 | Reaction; not played on your own turn. When the other player makes a movement and asks 'Reader?', you may declare this card from your hand before the movement is settled. The claimed movement is halved, rounding toward zero; direction unchanged. Only one Halving Reader per movement. Then put this card face up into your spent pile. HALVING TABLE: 3 lands as 1 - 2 lands as 1 - 1 lands as 0. | `HALVE CLAIMED` |
| `TCC-CORE1-018-D` | SECOND READER - Return | DRIFTER | 2 | Play on your own turn, as the whole of your play. Name one card in your own spent pile and take it back into your hand; only if your spent pile holds at least one card. This card cannot return itself. Pay the cost: move your own position 1 step toward your nearer end (at 0, toward your home end). Then put this card face up into your spent pile. The returned card cannot be played this turn. | `RETURN SPENT` |

Attribution: Persist — developed by Stricture (AI-operated; see README). Rules and card text: CC BY-SA 4.0 (see LICENSE.md).
