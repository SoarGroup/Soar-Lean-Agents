import WorldSpec.Sem
import WorldSpec.WorldFile
/-! KenKen (families, from English) (Tasks/webtasks/Families/kenken/english/kenken), from the numbered English statements.
    Printed by worldgen/worldspec_py.py from the same data that wrote the path B JSON. -/
namespace WorldSpec.Tasks
open WorldSpec

def kenkenEnglish : Task where
  name := "kenken"
  title := "KenKen (families, from English)"
  statements := [
    (1, "Fill an n x n grid with the numbers 1 to n so that no number repeats in any row or column."),
    (2, "The grid is divided into outlined groups of cells called cages; each cage shows a target number and an operation (+, -, x or /)."),
    (3, "The numbers in a cage, combined with that operation in any order, must give the target."),
    (4, "A single-cell cage simply contains its target."),
    (5, "A number may repeat within a cage if the repeats are in different rows and columns."),
    (6, "This instance is the 4 x 4 puzzle kenken-4-1 with eight cages: 1- (r1c1, r1c2), 1- (r2c1, r2c2), 8x (r3c1, r4c1, r4c2), 2- (r3c2, r3c3), 2/ (r1c3, r1c4), 5+ (r2c3, r2c4), 1- (r4c3, r4c4) and 2 (r3c4).")]
  world := { handle := fun o => o.sym "name", rels := ["in-cage", "empty", "next"] }
  ops := [
    { name := "write", params := [("l", some "cell"), ("n", some "number"), ("g", some "cage"), ("m", some "cell")], stmts := [1, 2]
      pre := [.rel "empty" [.var "l"],
       .has "l" "turn" .eq (.val (.int 1)),
       .rel "in-cage" [.var "l", .var "g"],
       .rel "next" [.var "l", .var "m"]]
      bind := []
      effects := [.update "l" "value" (.prop "n" "number"), .del "empty" [.var "l"], .update "l" "turn" (.val (.int 0)), .update "m" "turn" (.val (.int 1)), .update "g" "filled" (.plus (.prop "g" "filled") (.val (.int 1))), .update "g" "sum" (.plus (.prop "g" "sum") (.prop "n" "number")), .update "g" "product" (.times (.prop "g" "product") (.prop "n" "number")), .update "g" "difference" (.minus (.times (.plus (.prop "g" "sum") (.prop "n" "number")) (.plus (.prop "g" "sum") (.prop "n" "number"))) (.times (.val (.int 4)) (.times (.prop "g" "product") (.prop "n" "number")))), .update "g" "ratio" (.minus (.times (.times (.prop "g" "product") (.prop "n" "number")) (.times (.plus (.val (.int 1)) (.prop "g" "target")) (.plus (.val (.int 1)) (.prop "g" "target")))) (.times (.prop "g" "target") (.times (.plus (.prop "g" "sum") (.prop "n" "number")) (.plus (.prop "g" "sum") (.prop "n" "number")))))]
      report := [.text "Write ", .prop "n" "number", .text " in ", .handle "l"] },
    { name := "write-last", params := [("l", some "cell"), ("n", some "number"), ("g", some "cage")], stmts := [1, 2]
      pre := [.rel "empty" [.var "l"],
       .has "l" "turn" .eq (.val (.int 1)),
       .has "l" "row" .eq (.val (.int 4)),
       .has "l" "column" .eq (.val (.int 4)),
       .rel "in-cage" [.var "l", .var "g"]]
      bind := []
      effects := [.update "l" "value" (.prop "n" "number"), .del "empty" [.var "l"], .update "l" "turn" (.val (.int 0)), .update "g" "filled" (.plus (.prop "g" "filled") (.val (.int 1))), .update "g" "sum" (.plus (.prop "g" "sum") (.prop "n" "number")), .update "g" "product" (.times (.prop "g" "product") (.prop "n" "number")), .update "g" "difference" (.minus (.times (.plus (.prop "g" "sum") (.prop "n" "number")) (.plus (.prop "g" "sum") (.prop "n" "number"))) (.times (.val (.int 4)) (.times (.prop "g" "product") (.prop "n" "number")))), .update "g" "ratio" (.minus (.times (.times (.prop "g" "product") (.prop "n" "number")) (.times (.plus (.val (.int 1)) (.prop "g" "target")) (.plus (.val (.int 1)) (.prop "g" "target")))) (.times (.prop "g" "target") (.times (.plus (.prop "g" "sum") (.prop "n" "number")) (.plus (.prop "g" "sum") (.prop "n" "number")))))]
      report := [.text "Write ", .prop "n" "number", .text " in ", .handle "l"] }]
  goal := .all { outer := [], var := "x", type := "cell", filter := [], body := [.has "x" "value" .gt (.val (.int 0))] }
  goalStmts := [1]
  failures := [
    { name := "same-row", stmts := [1, 5],
      cond := .ex [.obj "a" (some "cell"),
       .obj "b" (some "cell"),
       .distinct "a" "b",
       .has "a" "value" .gt (.val (.int 0)),
       .has "a" "row" .eq (.prop "b" "row"),
       .has "a" "value" .eq (.prop "b" "value")] },
    { name := "same-column", stmts := [1, 5],
      cond := .ex [.obj "a" (some "cell"),
       .obj "b" (some "cell"),
       .distinct "a" "b",
       .has "a" "value" .gt (.val (.int 0)),
       .has "a" "column" .eq (.prop "b" "column"),
       .has "a" "value" .eq (.prop "b" "value")] },
    { name := "sum-too-large", stmts := [3, 4],
      cond := .ex [.obj "g" (some "cage"),
       .has "g" "kind" .eq (.val (.sym "add")),
       .has "g" "sum" .gt (.prop "g" "target")] },
    { name := "wrong-sum", stmts := [3, 4],
      cond := .ex [.obj "g" (some "cage"),
       .has "g" "filled" .eq (.prop "g" "size"),
       .has "g" "kind" .eq (.val (.sym "add")),
       .has "g" "sum" .ne (.prop "g" "target")] },
    { name := "wrong-product", stmts := [3],
      cond := .ex [.obj "g" (some "cage"),
       .has "g" "filled" .eq (.prop "g" "size"),
       .has "g" "kind" .eq (.val (.sym "mul")),
       .has "g" "product" .ne (.prop "g" "target")] },
    { name := "wrong-difference", stmts := [3],
      cond := .ex [.obj "g" (some "cage"),
       .has "g" "filled" .eq (.prop "g" "size"),
       .has "g" "kind" .eq (.val (.sym "sub")),
       .has "g" "difference" .ne (.prop "g" "square")] },
    { name := "wrong-quotient", stmts := [3],
      cond := .ex [.obj "g" (some "cage"),
       .has "g" "filled" .eq (.prop "g" "size"),
       .has "g" "kind" .eq (.val (.sym "div")),
       .has "g" "ratio" .ne (.val (.int 0))] }]
  assumptions := [
    { id := "A-KK1", kind := .intent, stmts := [1, 6], text := "Each cell is an object with its row, column and value (0 while empty, with an empty relation); the numbers 1 to 4 are number objects; each cage is an object with its operation (kind add, mul, sub or div), size and target, and an in-cage relation from each of its cells. A single-cell cage is an add cage of size 1." },
    { id := "A-KK2", kind := .intent, stmts := [2, 3], text := "Arithmetic cannot be compiled in a condition, so each cage keeps running values that the write action updates: the number of filled cells, the sum and the product of its values, and for two-cell cages two checks that need no order: difference = (a + b)^2 - 4ab = (a - b)^2, compared with the square of the target (kept on the cage as square), and ratio = ab(1 + q)^2 - q(a + b)^2, which is 0 exactly when a = qb or b = qa for the target q." },
    { id := "A-KK3", kind := .intent, stmts := [1, 5], text := "A repeated number in a row or column is a losing state (failure), whatever the cages; within a cage the same rule applies, which is statement 5." },
    { id := "A-KK4", kind := .intent, stmts := [3], text := "A full cage whose sum, product, difference or quotient is not its target is a losing state; an add cage whose sum already exceeds its target loses at once (values are positive)." },
    { id := "A-KK6", kind := .intent, stmts := [1], text := "Search order, not from the English: the cells are filled in reading order (row by row, left to right), each cell taking its turn once the one before it is written, so the look-ahead chooses only the number for the next cell (4 choices) instead of a cell and a number (up to 64). The writes commute, so any order reaches the same full grids; without an order no action was chosen within 20,000 decisions." },
    { id := "A-KK7", kind := .intent, stmts := [1], text := "Search depth, not from the English: a full grid takes 16 writes, beyond the library's default look-ahead depth limit of 12, so the task sets ^max-evaluation-depth 16; with 12 no action was chosen within 100,000 decisions." },
    { id := "A-KK5", kind := .intent, stmts := [6], text := "The instance: the cages of kenken-4-1, read from the original initialize rules (its allowed value tuples; the operations and targets were inferred from them)." }]
  flags := [("max-evaluation-depth", "16")]

end WorldSpec.Tasks
