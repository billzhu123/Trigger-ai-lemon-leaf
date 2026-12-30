# notebooks/

Jupyter / Google Colab notebooks for exploring data and training models.

- `Term1_Baseline.ipynb` - load the data, explore it, split it 60/20/20 and compute a baseline score.
- Add new notebooks with clear names, for example `Term2_Model.ipynb`.

## Good habits

- Run **Restart and run all** before you commit, so the notebook works from top to bottom.
- Use a fixed `random_state` (we use 42) so results can be repeated.
- Read data from `../data/`, never from a personal Drive path only you can open.
- **The test set stays untouched until Term 3.** Use the validation set to compare ideas.
- Keep outputs small. Clear huge printouts before committing.
