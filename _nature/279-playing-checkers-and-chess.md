---
title: 'Playing Checkers and Chess'
date: 2026-03-17
description: "From Shannon and minimax to Samuel's checkers program, Deep Blue, solved checkers and AlphaZero, games served as AI's laboratory for search and learning."
permalink: /nature/279-playing-checkers-and-chess/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 279
tags:
   - problem-solving
   - algorithms
   - search
   - artificial-intelligence
---

Games were among artificial intelligence's first laboratories. They offered something science rarely gets: precise rules, fully known states and an unambiguous measure of success. A board game is a small, clean world in which the program knows the legal moves, the goal and the current position, and nobody argues about who won. Yet simple rules can produce enormous spaces of possibility. Checkers and chess became proving grounds for search, heuristics and learning, and they changed what people believed machines could do.

## Game Trees and Minimax

In 1950 Claude Shannon published "Programming a Computer for Playing Chess", the paper that set the agenda for decades. He estimated that the number of possible chess games is around $$10^{120}$$, far beyond any conceivable computer, and he described two strategies. A "Type A" program would examine every move to a fixed, shallow depth; a "Type B" program would look selectively, following only promising lines more deeply, as human players do.

Both strategies work on a **game tree**. The current position is the root, each legal move leads to a new position, each reply branches again, and so on. For two-player zero-sum games, where one player's gain is the other's loss, the basic decision rule is **minimax**: choose the move whose worst-case outcome is best, assuming the opponent always replies as well as possible. Written recursively, the value of a state $$s$$ is

$$
V(s)=
\begin{cases}
U(s), & \text{if terminal}\\
\max_a V(T(s,a)), & \text{our turn}\\
\min_a V(T(s,a)), & \text{opponent's turn}
\end{cases}
$$

where $$U(s)$$ is the result of a finished game and $$T(s,a)$$ is the position reached by playing move $$a$$ in $$s$$. The idea is simple; the tree is not.

Because no program can search to the end of every chess game, it stops at a limited depth and estimates how good the position is. This estimate is the **evaluation function**. A classical one adds up material (a pawn counted as one point, a knight or bishop about three, a rook five, a queen nine) and adjusts for king safety, mobility and pawn structure. It approximates the chances of winning, and heuristic knowledge takes the place of impossible full search. A fixed depth creates its own problem, however. A program may play a pointless delaying move that pushes an unavoidable loss just past the depth it can see, and judge the position fine. This is the **horizon effect**. One remedy is **quiescence search**: in tactically unstable positions, with captures or checks still pending, the program keeps searching until the position is quiet, and only then evaluates it.

## Making Search Smart

Plain minimax wastes effort on branches that cannot change the decision. **Alpha–beta pruning** removes them while returning exactly the same result. The reasoning is simple. If I have already found a move that guarantees a certain outcome, and I discover that another move lets my opponent force something worse for me, I need not explore that move any further. One refutation is enough. With good luck the savings are huge: if the best moves are examined first, alpha–beta can search roughly twice as deep as minimax in the same time. That is why **move ordering**, trying captures and previously strong moves first, matters so much. Heuristics improve search.

Engines added further tools. **Iterative deepening** searches to depth 1, then 2, then 3, and so on, so a reasonable move is always ready if time runs out, and each shallow search improves the move ordering for the next. **Transposition tables** store positions already evaluated, because different move orders often reach the same position; memory turns the tree into a graph. **Opening books** stored well-studied early moves so the engine did not have to rediscover centuries of theory. At the other end, **endgame tablebases** solve positions with few pieces exactly, by working backward from every possible checkmate. In those positions chess is fully computed, and today's tablebases cover every position with up to seven pieces on the board.

## Samuel and Checkers

Checkers produced one of the most important early results. Arthur Samuel at IBM began writing checkers programs in the early 1950s, and his 1959 paper, "Some Studies in Machine Learning Using the Game of Checkers", helped popularise the term *machine learning*. What made the work remarkable was not the search but the fact that the program improved its own evaluation function through experience, partly by playing against copies of itself. Instead of relying only on fixed human knowledge, it learned which features of a position mattered. In 1962 it beat a respected amateur player, a widely reported result. Self-play, generating training experience without an external opponent, later became central to game-playing AI.

The story of checkers also ended in a way chess has not. Jonathan Schaeffer's program Chinook became the first computer to win a human world championship title in 1994. In 2007 Schaeffer's team announced in *Science* that checkers had been weakly solved: with perfect play by both sides from the standard starting position, the result is a draw. The game has about $$5 \times 10^{20}$$ possible positions. The work took nearly two decades, and the proof needed to examine only a tiny fraction of them. Chess, with far more positions, remains unsolved. Nobody knows whether perfect play from the starting position wins for White or ends in a draw.

## Deep Blue and the Human Way

In May 1997 IBM's Deep Blue defeated the world champion Garry Kasparov 3.5–2.5 in a six-game match under standard time controls, a year after Kasparov had beaten an earlier version 4–2. Deep Blue used custom chess chips to examine around 200 million positions per second, along with a carefully tuned evaluation function, an opening book prepared with grandmasters and endgame databases. It was not human-like thinking, but calling it "just brute force" hides the design behind it. Raw speed is useless without pruning, evaluation, move ordering and memory. Much of the intelligence lies in deciding what not to search.

Human players work very differently. They examine a handful of positions per move, not millions, and rely on pattern recognition, strategic understanding and selective calculation, which is much closer to Shannon's Type B. Studies by Adriaan de Groot in the 1940s, and later by William Chase and Herbert Simon in 1973, showed that masters could reconstruct a position from a real game after seeing it for a few seconds, while novices could not. But when the pieces were placed at random, the masters' advantage almost disappeared. Experts see meaningful groups of pieces, called chunks, not isolated pieces. For a long time machines were stronger at tactical calculation and consistency, and humans at long-term strategy and explaining their choices. Modern engines now play both sides of the game better than any human, though by very different means.

For decades chess had been seen as a symbol of intelligence. Once computers dominated it, people began to describe it as "just search", a clear case of the AI effect. A chess engine can also be superhuman at chess while having no common sense, no language and no physical skill. Mastering one game does not imply general intelligence.

## Go and Learned Intuition

Go was a harder challenge. Its branching factor is around 250 legal moves per position, against roughly 35 in chess, and nobody had found a good hand-written evaluation function, because the value of a position depends on subtle, whole-board patterns. DeepMind's AlphaGo, which beat Lee Sedol in 2016, combined three parts. A **policy network** predicted promising moves, which narrowed the branching factor. A **value network** estimated the probability of winning from a position, replacing much expensive deep search. **Monte Carlo Tree Search** sampled possible futures and gradually concentrated effort on the most promising branches. Its 37th move in the second game, played on the fifth line where professionals rarely play, at first looked like a mistake to commentators and later came to be seen as a brilliant, original idea.

AlphaZero, announced in 2017, went further. Given only the rules, it learned chess, shogi and Go through self-play, without opening books or human-designed evaluation features, and after training that took hours for chess and shogi and days for Go, it beat a world-champion program in each game. Earlier systems relied on features chosen by human experts; AlphaZero learned its own representations. Yet deep learning did not replace search. It improved it. The strongest game systems combine learned intuition with deliberate search, a pattern that recurs throughout AI.

## What Games Teach and What They Leave Out

Games let researchers test planning, evaluation, learning and competition in clean experimental worlds, and that is also their limit. Chess has fixed rules, a clear goal and no changing physics, while real intelligence must deal with uncertain rules, unclear goals and a world that does not stay still. Games also raise questions that reach beyond them. An engine may recommend an excellent move with no explanation a human could follow, an early form of today's interpretability problem. Machine moves have surprised experts and been called creative, which raises the question of whether machines can produce genuinely new strategies. After his loss Kasparov promoted "advanced chess", in which humans and computers play together as teams, an early example of hybrid human-machine decision-making.

Perhaps the deepest lesson is about reasoning itself. A chess engine asks, over and over, "if I move here, what can happen next?" Search is a kind of mechanised imagination, a systematic exploration of possible futures. But exploring futures is not enough; they must also be ranked, and the evaluation function is where the program's values live. Game playing combines a model, a search and a goal, which is a compact picture of intelligence in general. And every time a game falls to computers, we discover that we had mistaken an unsolved task for a uniquely human ability. Boards and legal moves, however, are handed to the program ready-made. The real world does not come pre-labelled, and before a machine can search it, it has to represent what it knows.
