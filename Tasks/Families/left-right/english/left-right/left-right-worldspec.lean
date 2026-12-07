import WorldSpec.Sem
import WorldSpec.WorldFile
/-! Left or right (families, from English) (Tasks/webtasks/Families/left-right/english/left-right), from the numbered English statements.
    Printed by worldgen/worldspec_py.py from the same data that wrote the path B JSON. -/
namespace WorldSpec.Tasks
open WorldSpec

def leftRightEnglish : Task where
  name := "left-right"
  title := "Left or right (families, from English)"
  statements := [
    (1, "You may move either left or right, once."),
    (2, "Moving right earns a reward of +1 and moving left a reward of -1."),
    (3, "You are not told this in advance: over repeated tries, learn to choose the better direction.")]
  world := { handle := fun o => o.sym "name", rels := [] }
  ops := [
    { name := "move", params := [("a", some "agent"), ("d", some "direction")], stmts := [1]
      pre := [.has "a" "moved" .eq (.val (.int 0))]
      bind := []
      effects := [.update "a" "location" (.prop "d" "offset"), .update "a" "moved" (.val (.int 1))]
      report := [.text "Move ", .handle "d"] }]
  goal := .ex [.obj "a" (some "agent"),
     .has "a" "moved" .eq (.val (.int 1))]
  goalStmts := [1]
  assumptions := [
    { id := "A-LR1", kind := .intent, stmts := [1], text := "An agent object with a location (0 at the start) and whether it has moved; the directions are objects with an offset (left -1, right 1). One move sets the location to the offset; the task ends after it (goal: moved)." },
    { id := "A-LR2", kind := .intent, stmts := [2], text := "The rewards are given while the agent is at the location a move leads to: +1 at 1 (right), -1 at -1 (left)." },
    { id := "A-LR3", kind := .intent, stmts := [3], text := "\"not told in advance ... learn\": reinforcement learning (WorldSpec rl): the moves are indifferent, so no look-ahead compares them, and the choice is epsilon-greedy over the values RL learns for each direction from the rewards, over repeated episodes." }]
  rewards := [
    { name := "right", stmts := [2], value := 1,
      cond := .ex [.obj "a" (some "agent"),
       .has "a" "location" .eq (.val (.int 1))] },
    { name := "left", stmts := [2], value := -1,
      cond := .ex [.obj "a" (some "agent"),
       .has "a" "location" .eq (.val (.int (-1)))] }]
  rl := true

end WorldSpec.Tasks
