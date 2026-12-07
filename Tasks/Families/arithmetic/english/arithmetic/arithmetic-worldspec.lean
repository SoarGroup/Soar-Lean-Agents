import WorldSpec.Sem
import WorldSpec.WorldFile
/-! Multi-column arithmetic (families, from English) (Tasks/webtasks/Families/arithmetic/english/arithmetic), from the numbered English statements.
    Printed by worldgen/worldspec_py.py from the same data that wrote the path B JSON. -/
namespace WorldSpec.Tasks
open WorldSpec

def arithmeticEnglish : Task where
  name := "arithmetic"
  title := "Multi-column arithmetic (families, from English)"
  statements := [
    (1, "Solve multi-digit addition and subtraction problems column by column, as taught in school."),
    (2, "Write the numbers one above the other and work from the ones column leftwards."),
    (3, "Carry 1 to the next column when a column's sum is 10 or more."),
    (4, "Borrow from the next column when a digit to subtract is larger than the digit above it."),
    (5, "The goal is to give the correct answer to each problem."),
    (6, "This instance solves one addition and one subtraction problem: 456 + 789 and 503 - 278.")]
  world := { handle := fun o => o.sym "name", rels := ["left"] }
  ops := [
    { name := "add-column", params := [("c", some "column"), ("l", some "column")], stmts := [1, 2, 3]
      pre := [.has "c" "kind" .eq (.val (.sym "add")),
       .has "c" "ready" .eq (.val (.int 1)),
       .has "c" "done" .eq (.val (.int 0)),
       .rel "left" [.var "c", .var "l"]]
      bind := []
      effects := [.update "c" "answer" (.rem (.plus (.plus (.prop "c" "top") (.prop "c" "bottom")) (.prop "c" "carry")) (.val (.int 10))), .update "c" "done" (.val (.int 1)), .update "l" "carry" (.quot (.plus (.plus (.prop "c" "top") (.prop "c" "bottom")) (.prop "c" "carry")) (.val (.int 10))), .update "l" "ready" (.val (.int 1))]
      report := [.text "Add column ", .handle "c"] },
    { name := "add-last-column", params := [("c", some "column")], stmts := [1, 3]
      pre := [.has "c" "kind" .eq (.val (.sym "add")),
       .has "c" "ready" .eq (.val (.int 1)),
       .has "c" "done" .eq (.val (.int 0)),
       .has "c" "last" .eq (.val (.int 1))]
      bind := []
      effects := [.update "c" "answer" (.plus (.plus (.prop "c" "top") (.prop "c" "bottom")) (.prop "c" "carry")), .update "c" "done" (.val (.int 1))]
      report := [.text "Add the last column ", .handle "c"] },
    { name := "subtract-column", params := [("c", some "column"), ("l", some "column")], stmts := [1, 2]
      pre := [.has "c" "kind" .eq (.val (.sym "sub")),
       .has "c" "ready" .eq (.val (.int 1)),
       .has "c" "done" .eq (.val (.int 0)),
       .rel "left" [.var "c", .var "l"],
       .has "c" "avail" .ge (.prop "c" "bottom")]
      bind := []
      effects := [.update "c" "answer" (.minus (.prop "c" "avail") (.prop "c" "bottom")), .update "c" "done" (.val (.int 1)), .update "l" "ready" (.val (.int 1))]
      report := [.text "Subtract column ", .handle "c"] },
    { name := "subtract-column-borrow", params := [("c", some "column"), ("l", some "column")], stmts := [1, 2, 4]
      pre := [.has "c" "kind" .eq (.val (.sym "sub")),
       .has "c" "ready" .eq (.val (.int 1)),
       .has "c" "done" .eq (.val (.int 0)),
       .rel "left" [.var "c", .var "l"],
       .has "c" "avail" .lt (.prop "c" "bottom")]
      bind := []
      effects := [.update "c" "answer" (.minus (.plus (.prop "c" "avail") (.val (.int 10))) (.prop "c" "bottom")), .update "c" "done" (.val (.int 1)), .update "l" "avail" (.minus (.prop "l" "avail") (.val (.int 1))), .update "l" "ready" (.val (.int 1))]
      report := [.text "Subtract column ", .handle "c", .text ", borrowing from the next column"] },
    { name := "subtract-last-column", params := [("c", some "column")], stmts := [1]
      pre := [.has "c" "kind" .eq (.val (.sym "sub")),
       .has "c" "ready" .eq (.val (.int 1)),
       .has "c" "done" .eq (.val (.int 0)),
       .has "c" "last" .eq (.val (.int 1)),
       .has "c" "avail" .ge (.prop "c" "bottom")]
      bind := []
      effects := [.update "c" "answer" (.minus (.prop "c" "avail") (.prop "c" "bottom")), .update "c" "done" (.val (.int 1))]
      report := [.text "Subtract the last column ", .handle "c"] }]
  goal := .all { outer := [], var := "x", type := "column", filter := [], body := [.has "x" "done" .eq (.val (.int 1))] }
  goalStmts := [5]
  assumptions := [
    { id := "A-AR1", kind := .intent, stmts := [1, 2, 6], text := "Each column of a problem is an object: its kind (add or sub), its place (1 = ones), the top and bottom digits, and a left relation to the next column. The ones column starts ready; a column becomes ready when the column to its right is done. The leftmost column is marked last." },
    { id := "A-AR2", kind := .intent, stmts := [3], text := "Addition: a column adds top, bottom and the carry it received; its answer digit is the sum mod 10 and the carry to the next column the sum div 10 (0 or 1). The last column writes its whole sum, so a final carry shows as a leading 1 (456 + 789 = 1245)." },
    { id := "A-AR3", kind := .intent, stmts := [4], text := "Subtraction: borrowing lowers the next column's top digit, so each column keeps avail = its top digit less what was borrowed from it, in a property beside top, since arithmetic cannot be compiled in a condition. A column whose avail is below its bottom digit adds 10 and lowers the next column's avail by 1; borrowing from a 0 leaves -1 there, which borrows in turn (503 - 278 = 225). The top number is assumed not smaller than the bottom one." },
    { id := "A-AR4", kind := .intent, stmts := [6], text := "The problems: the family's addition and subtraction agents generate random problems; this instance fixes one 3-digit problem of each kind, chosen so that every addition column carries and the subtraction borrows across a 0. Not from the original rules." },
    { id := "A-AR5", kind := .intent, stmts := [5], text := "\"the correct answer\": every column has its answer digit (done = 1); the answers are in the columns' answer properties." }]

end WorldSpec.Tasks
