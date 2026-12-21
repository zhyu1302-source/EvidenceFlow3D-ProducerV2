# Paired mesh evaluation

Run python cdt.py for a synthetic check. The stability function expects matched full and filtered scores with objects in rows and repeated evaluations in columns. The screen function expects one column per loss contrast across the entire decision family. Choose task margins before inspecting outcomes.

Run python evaluate.py with scores.csv from the accompanying evaluation code package in this directory. Dependencies include NumPy, pandas and SciPy. The CSV contains model, anonymized obj, m (policy), seed, cd, forward, reverse and faces. Distances are normalized, unsquared distances. The script recomputes the fixed-connectivity baseline panel and exploratory input face-count split. No original photographs or mesh assets are hosted here.