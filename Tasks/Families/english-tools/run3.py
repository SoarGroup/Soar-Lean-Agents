"""run3.py: merged into run2.py on 7 Dec 2026 (Soar – To-do row 34); kept so that older commands still work.
Runs run2.py with the same arguments. Can be deleted."""
import os, runpy, sys
sys.argv[0] = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'run2.py')
runpy.run_path(sys.argv[0], run_name='__main__')
