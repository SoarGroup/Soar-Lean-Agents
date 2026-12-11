import Lake
open Lake DSL

package cmcsoar

@[default_target]
lean_lib CMC

@[default_target]
lean_lib Soar

@[default_target]
lean_lib ACTR

lean_exe «soar-lean» where
  root := `Main

lean_exe «actr-lean» where
  root := `ActrMain
