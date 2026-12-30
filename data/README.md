# data/

Put the **dataset files** your project uses here (for example `plant_pal_demo.csv`).

## What goes here

- Small CSV or image datasets that you made yourself or that have a licence allowing you to share them.
- For each dataset, add a line to the **Dataset** section of the main README: source, licence, size, features and label.
- Large files (over about 50 MB) should not go in Git. Put a download link and instructions in the main README instead.

## What never goes here

- **No private data.** No real names, faces, photos of people, voices, addresses, emails, phone numbers, school names, student IDs, health information or anything else that could identify a person.
- No data you do not have permission to use.
- No passwords, keys or tokens.

If you must work with something sensitive while testing, keep it in `data/private/`. That folder is listed in `.gitignore`, so Git will not add it. Remember: `.gitignore` only stops *new* files. If something private was already committed, tell your coach.
