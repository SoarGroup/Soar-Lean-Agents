# Source of Thor's semantic memory

`Soar/soar-library/thor-soar/smem-knowledge/` holds compiled files. Change the source here and compile it; a change made
only in the compiled files is lost at the next compile. All of this was in THOR-Soar (`agent/smem-knowledge`,
`tools/smem_knowledge_compiler`) until library v2.85.

| Here | What it is |
|---|---|
| `src/`, `templates/` | The source files, with template instances, and the templates (Aaron Mininger) |
| `compile-smem.sh`, `CompileSmem.bat` | Compile them into the library's folder |
| `smem_knowledge_compiler/` | The compiler. `AffordanceMatrix.py` (Peter Lindes) makes an affordance matrix from `src/affordances.soar`; the library doesn't load one, because its rules read affordances from the class list |
| `start-up-memory/` | The exported object memory of FloorPlan1 and `generate_smem_object_locations.py`, which makes `smem --add` commands from it (THOR-Soar's former `_smem-object-adds.soar`) |

`smem-knowledge_source.soar` and `_thor-soar-semantic-memory.soar` in the library's folder are not compiled. In the second
one the order of the records matters: of two objects that match a query equally well, the later one is retrieved.
