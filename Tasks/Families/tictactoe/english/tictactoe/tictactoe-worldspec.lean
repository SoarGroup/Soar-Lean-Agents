import WorldSpec.Sem
import WorldSpec.WorldFile
/-! Tic-tac-toe (families, from English) (Tasks/webtasks/Families/tictactoe/english/tictactoe), from the numbered English statements.
    Printed by worldgen/worldspec_py.py from the same data that wrote the path B JSON. -/
namespace WorldSpec.Tasks
open WorldSpec

def tictactoeEnglish : Task where
  name := "tictactoe"
  title := "Tic-tac-toe (families, from English)"
  statements := [
    (1, "Two players take turns marking empty squares of a 3 x 3 grid, one with X and the other with O."),
    (2, "The first to get three of their marks in a row, column or diagonal wins."),
    (3, "If all nine squares fill with no line, the game is a draw."),
    (4, "The board starts empty.")]
  world := { handle := fun o => o.sym "name", rels := ["in-line"] }
  ops := [
    { name := "mark-x", params := [("q", some "square")], stmts := [1]
      pre := [.has "q" "mark" .eq (.val (.sym "empty"))]
      bind := []
      effects := [.update "q" "mark" (.val (.sym "x"))]
      report := [.text "X on ", .handle "q"] },
    { name := "mark-o", params := [("q", some "square")], stmts := [1]
      pre := [.has "q" "mark" .eq (.val (.sym "empty"))]
      bind := []
      effects := [.update "q" "mark" (.val (.sym "o"))]
      report := [.text "O on ", .handle "q"]
      player := "opponent" }]
  goal := .ex [.obj "l" (some "line"),
     .obj "a" (some "square"),
     .obj "b" (some "square"),
     .obj "c" (some "square"),
     .rel "in-line" [.var "a", .var "l"],
     .rel "in-line" [.var "b", .var "l"],
     .rel "in-line" [.var "c", .var "l"],
     .distinct "a" "b",
     .distinct "a" "c",
     .distinct "b" "c",
     .has "a" "mark" .eq (.val (.sym "x")),
     .has "b" "mark" .eq (.val (.sym "x")),
     .has "c" "mark" .eq (.val (.sym "x"))]
  goalStmts := [2]
  failures := [
    { name := "opponent-three", stmts := [2],
      cond := .ex [.obj "l" (some "line"),
       .obj "a" (some "square"),
       .obj "b" (some "square"),
       .obj "c" (some "square"),
       .rel "in-line" [.var "a", .var "l"],
       .rel "in-line" [.var "b", .var "l"],
       .rel "in-line" [.var "c", .var "l"],
       .distinct "a" "b",
       .distinct "a" "c",
       .distinct "b" "c",
       .has "a" "mark" .eq (.val (.sym "o")),
       .has "b" "mark" .eq (.val (.sym "o")),
       .has "c" "mark" .eq (.val (.sym "o"))] }]
  assumptions := [
    { id := "A-TT1", kind := .intent, stmts := [1, 4], text := "Nine square objects with a row, a column and a mark (empty, x or o; all empty at the start), and eight line objects (three rows, three columns, two diagonals) with an in-line relation from each of their squares." },
    { id := "A-TT2", kind := .intent, stmts := [1], text := "The agent plays X and moves first; the opponent plays O. The opponent is the environment (WorldSpec player opponent): its mark-o moves arrive on the input-link and are applied to the world; the agent proposes its own move only on its turn, after the opponent's last move is applied. Look-ahead covers the agent's own moves only (as the Rosie tic-tac-toe, JL 16 Nov 2026)." },
    { id := "A-TT3", kind := .intent, stmts := [2], text := "The goal is three X in one line; three O in one line is a losing state." },
    { id := "A-TT4", kind := .intent, stmts := [3], text := "A draw (the board full, no line) is neither: the environment ends the game when the side to move has no move." },
    { id := "A-TT5", kind := .intent, stmts := [1], text := "No generated slot order (World-Conventions L21-001): the squares are not filled in a fixed order in a game." }]
  slotOrder := false

end WorldSpec.Tasks
