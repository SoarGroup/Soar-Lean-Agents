import WorldSpec.Sem
import WorldSpec.WorldFile
/-! Knight's tour, counting closed tours (families, from English) (Tasks/webtasks/Families/knights/english/knights), from the numbered English statements.
    Printed by worldgen/worldspec_py.py from the same data that wrote the path B JSON. -/
namespace WorldSpec.Tasks
open WorldSpec

def knightsEnglish : Task where
  name := "knights"
  title := "Knight's tour, counting closed tours (families, from English)"
  statements := [
    (1, "A chess knight moves in an L: two squares in one direction and one square at right angles."),
    (2, "Starting from a given square, move the knight so that it lands on every square of the board exactly once."),
    (3, "This instance uses a 6 x 6 board, and the knight starts on b3 (column 2, row 3)."),
    (4, "The task is to find many solutions, not one: search all tours from the start square, backing up after each tour and at each dead end, and count the closed tours (a closed tour ends a knight's move away from the start)."),
    (5, "Stop after 100 closed tours, after 30,000 moves (each knight move and each backup counts), or when the search is exhausted, and report the count.")]
  world := { handle := fun o => o.sym "name", rels := ["knight-move", "at", "untried"] }
  derived := [
    { name := "stuck", vars := ["q"], stmts := [4],
      defn := [.obj "q" (some "square"),
       .none [.obj "u" (some "square"), .rel "untried" [.var "q", .var "u"], .has "u" "visited" .eq (.val (.int 0))]] },
    { name := "open-end", vars := ["q"], stmts := [4],
      defn := [.obj "q" (some "square"),
       .none [.obj "z" (some "square"), .rel "knight-move" [.var "q", .var "z"], .has "z" "start" .eq (.val (.int 1))]] }]
  ops := [
    { name := "move", params := [("n", some "knight"), ("q", some "square"), ("t", some "square")], stmts := [1, 2, 4]
      pre := [.rel "at" [.var "n", .var "q"],
       .rel "untried" [.var "q", .var "t"],
       .has "t" "visited" .eq (.val (.int 0)),
       .has "n" "finished" .eq (.val (.int 0))]
      bind := []
      effects := [.change "at" [.var "n", .var "q"] 2 (.var "t"), .del "untried" [.var "q", .var "t"], .add "prev" [.var "t", .var "q"], .update "t" "visited" (.val (.int 1)), .update "n" "steps" (.plus (.prop "n" "steps") (.val (.int 1))), .update "n" "moves" (.plus (.prop "n" "moves") (.val (.int 1))), .each [.rel "knight-move" [.var "t", .var "u"]] (.add "untried" [.var "t", .var "u"])]
      report := [] },
    { name := "back-up", params := [("n", some "knight"), ("q", some "square"), ("b", some "square")], stmts := [4, 5]
      pre := [.rel "at" [.var "n", .var "q"],
       .rel "prev" [.var "q", .var "b"],
       .rel "stuck" [.var "q"],
       .has "n" "steps" .lt (.prop "n" "size"),
       .has "n" "finished" .eq (.val (.int 0))]
      bind := []
      effects := [.change "at" [.var "n", .var "q"] 2 (.var "b"), .update "q" "visited" (.val (.int 0)), .del "prev" [.var "q", .var "b"], .each [.rel "untried" [.var "q", .var "u"]] (.del "untried" [.var "q", .var "u"]), .update "n" "steps" (.minus (.prop "n" "steps") (.val (.int 1))), .update "n" "moves" (.plus (.prop "n" "moves") (.val (.int 1)))]
      report := [] },
    { name := "back-up-after-tour", params := [("n", some "knight"), ("q", some "square"), ("b", some "square")], stmts := [4, 5]
      pre := [.rel "at" [.var "n", .var "q"],
       .rel "prev" [.var "q", .var "b"],
       .has "n" "recorded" .eq (.val (.int 1)),
       .has "n" "finished" .eq (.val (.int 0))]
      bind := []
      effects := [.change "at" [.var "n", .var "q"] 2 (.var "b"), .update "q" "visited" (.val (.int 0)), .del "prev" [.var "q", .var "b"], .each [.rel "untried" [.var "q", .var "u"]] (.del "untried" [.var "q", .var "u"]), .update "n" "steps" (.minus (.prop "n" "steps") (.val (.int 1))), .update "n" "moves" (.plus (.prop "n" "moves") (.val (.int 1))), .update "n" "recorded" (.val (.int 0))]
      report := [] },
    { name := "record-closed-tour", params := [("n", some "knight"), ("q", some "square"), ("z", some "square")], stmts := [2, 4]
      pre := [.rel "at" [.var "n", .var "q"],
       .has "n" "steps" .eq (.prop "n" "size"),
       .has "n" "recorded" .eq (.val (.int 0)),
       .has "z" "start" .eq (.val (.int 1)),
       .rel "knight-move" [.var "q", .var "z"],
       .has "n" "finished" .eq (.val (.int 0))]
      bind := []
      effects := [.update "n" "tours" (.plus (.prop "n" "tours") (.val (.int 1))), .update "n" "closed" (.plus (.prop "n" "closed") (.val (.int 1))), .update "n" "recorded" (.val (.int 1))]
      report := [] },
    { name := "record-open-tour", params := [("n", some "knight"), ("q", some "square")], stmts := [2, 4]
      pre := [.rel "at" [.var "n", .var "q"],
       .has "n" "steps" .eq (.prop "n" "size"),
       .has "n" "recorded" .eq (.val (.int 0)),
       .rel "open-end" [.var "q"],
       .has "n" "finished" .eq (.val (.int 0))]
      bind := []
      effects := [.update "n" "tours" (.plus (.prop "n" "tours") (.val (.int 1))), .update "n" "recorded" (.val (.int 1))]
      report := [] },
    { name := "finish-closed-tours", params := [("n", some "knight")], stmts := [5]
      pre := [.has "n" "closed" .ge (.val (.int 100)),
       .has "n" "finished" .eq (.val (.int 0))]
      bind := []
      effects := [.update "n" "finished" (.val (.int 1))]
      report := [.text "Stopped after 100 closed tours: ", .prop "n" "tours", .text " tours, ", .prop "n" "closed", .text " closed, ", .prop "n" "moves", .text " moves"] },
    { name := "finish-moves", params := [("n", some "knight")], stmts := [5]
      pre := [.has "n" "moves" .ge (.val (.int 30000)),
       .has "n" "finished" .eq (.val (.int 0))]
      bind := []
      effects := [.update "n" "finished" (.val (.int 1))]
      report := [.text "Stopped after 30,000 moves: ", .prop "n" "tours", .text " tours, ", .prop "n" "closed", .text " closed"] },
    { name := "finish-exhausted", params := [("n", some "knight"), ("q", some "square")], stmts := [5]
      pre := [.rel "at" [.var "n", .var "q"],
       .has "q" "start" .eq (.val (.int 1)),
       .rel "stuck" [.var "q"],
       .has "n" "finished" .eq (.val (.int 0))]
      bind := []
      effects := [.update "n" "finished" (.val (.int 1))]
      report := [.text "Search exhausted: ", .prop "n" "tours", .text " tours, ", .prop "n" "closed", .text " closed, ", .prop "n" "moves", .text " moves"] }]
  goal := .ex [.obj "n" (some "knight"),
     .has "n" "finished" .eq (.val (.int 1))]
  goalStmts := [5]
  assumptions := [
    { id := "A-KN1", kind := .intent, stmts := [1, 3], text := "36 square objects (column, row, visited, start) and a static knight-move relation between squares an L apart; a knight object with its counters: squares on the path (steps), moves, tours, closed tours, whether the current tour is recorded, finished, and the board size (36)." },
    { id := "A-KN2", kind := .intent, stmts := [2, 4], text := "Depth-first search on the board itself, with no look-ahead (WorldSpec indifferent): the path is an at relation for the knight and prev relations back to the start; untried relations record the moves not yet tried from each square on the path, added when the knight arrives on a square and removed by each move from it or when the knight backs up." },
    { id := "A-KN3", kind := .intent, stmts := [4], text := "A dead end (derived relation stuck): no untried move to an unvisited square. The knight backs up from it along prev, unmarking the square; after a full tour (steps = size) it records the tour and backs up. A closed tour ends a knight move from the start square (derived relation open-end for the others)." },
    { id := "A-KN4", kind := .intent, stmts := [5], text := "Stopping: 100 closed tours, 30,000 moves (moves and backups), or a dead end at the start square (exhausted); finished is the goal, and the finishing action reports the counts." },
    { id := "A-KN5", kind := .intent, stmts := [4], text := "Order of actions (WorldSpec priority): finishing first, then recording a tour, then backing up, then moving; the moves from a square are tried in random order (no Warnsdorff ordering: the English gives none)." }]
  slotOrder := false
  indifferent := true
  priority := [["finish-closed-tours", "finish-moves", "finish-exhausted"], ["record-closed-tour", "record-open-tour"], ["back-up", "back-up-after-tour"], ["move"]]

end WorldSpec.Tasks
