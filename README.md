# DH401 Project: Musical Consonance

This project studies how musical consonance changes within a piece or song, and whether chord/consonance patterns can help distinguish music categories.

The current main workflow uses three labels:

- `Classical`: all classical pieces.
- `Rock`: Billboard songs marked as Rock.
- `Non-rock`: Billboard songs not marked as Rock.

Note that in the classification step, the `Rock` and `Non-rock` labels are combined into a single category: `Popular`.

## Data Sources

- `data/PNAS/`
  - `pnas.1713206115.sd01.xlsx`
  - `pnas.1713206115.sd02.xlsx`
  - `pnas.1713206115.sd03.xlsx`
  - Source: Daniel L. Bowling, Dale Purves, and Kamraan Z. Gill (2018), *Vocal similarity predicts the relative attraction of musical chords*. These tables provide human consonance ratings for dyads, triads, and tetrads.

- `data/Classical/`
  - `Classical harmony/`: classical harmony TSV files.
  - `metadata_classical_harmony.tsv`: composer, year, collection, and file metadata.

- `data/Billboard/`
  - `McGill-Billboard/`: Billboard chord annotations, including `full.lab` and `salami_chords.txt`.
  - `billboard_without_rock_index.csv`: used as `Non-rock`.
  - `rock_index.csv`: used as `Rock`.

## Environment

Use Python 3.10+ or Anaconda. Install:

```bash
pip install pandas numpy matplotlib openpyxl scipy scikit-learn jupyter
```

Main dependencies:

- `pandas`, `numpy`: CSV loading and table processing.
- `matplotlib`: plots in the earlier notebooks.
- `openpyxl`: reading PNAS Excel files.
- `scipy`: t-tests and confidence intervals.
- `scikit-learn`: Random Forest classification.
- `jupyter`: running `.ipynb` notebooks.

## Run Order

The current structured workflow is organized by research question. Run the notebooks from the project root in this order:

1. `Q1.1_classical_scoring_process.ipynb`
   - Loads the PNAS consonance tables and classical harmony TSV files.
   - Writes the classical scored-chord tables, piece summary table, failure log, and classical plots under `output/classical/`.

2. `Q1.2_modern_scoring_process.ipynb`
   - Loads the PNAS consonance tables, Billboard chord annotations, and Pop/Rock metadata.
   - Writes the Billboard scored-chord tables, song summary table, group summary table, failure log, and Billboard plots under `output/billboard/`.

3. `Q1.3_classical_modern_comparison.ipynb`
   - Reads the classical and Billboard summary CSVs from `Q1.1` and `Q1.2`.
   - Compares Classical, Pop, and Rock consonance distributions and summary statistics.

4. `Q2_consonance_over_time.ipynb`
   - Reads the same summary CSVs.
   - Analyzes consonance trends over composition year and Billboard chart year.

5. `Q3_decade_variance_convergence.ipynb`
   - Reads the same summary CSVs.
   - Computes decade-level means, confidence intervals, and variance/convergence patterns.

6. `Q4_phase_analysis.ipynb`
   - Reads the scored-chord and summary CSVs from `Q1.1` and `Q1.2`.
   - Writes normalized progress-bin tables and Billboard section-level tables under `output/phase_analysis/`.

7. `Q5_classification_model.ipynb`
   - Reads the summary, event-level, and phase-bin CSVs from earlier steps.
   - Trains and evaluates the binary `Classical` vs `Popular` Random Forest classifier in notebook outputs.

## Output Guide

CSV documentation:

- `Classical_output_csv.md`: explains the scoring outputs in `output/classical/` and `output/billboard/`.
- `Phase_analysis_output_csv.md`: explains the outputs in `output/phase_analysis/`.

Main output folders:

- `output/classical/`
  - `classical_harmony_consonance_summary.csv`: one row per classical piece or movement.
  - `classical_harmony_all_scored_chords.csv`: event-level scored classical chords.
  - `classical_harmony_failed_files.csv`: files or events that could not be processed cleanly.
  - `scored_csv/*.csv`: per-piece scored-chord tables.
  - `curves/*.png`: per-piece consonance curves.
  - `top_10_consonance_pieces.png`, `bottom_10_consonance_pieces.png`, `folder_mean_consonance.png`, `composition_end_year_consonance.png`: summary plots.

- `output/billboard/`
  - `billboard_pop_rock_song_summary.csv`: one row per Billboard song.
  - `billboard_pop_rock_group_summary.csv`: Pop/Rock aggregate summaries.
  - `billboard_pop_rock_all_scored_chords.csv`: event-level scored Billboard chords.
  - `billboard_pop_rock_failed_files.csv`: files or events that could not be processed cleanly.
  - `scored_csv/*.csv`: per-song scored-chord tables.
  - `plots/*.png`: Billboard group, year, and top/bottom consonance plots.

- `output/phase_analysis/`
  - `billboard_progress_bins_by_song.csv`, `billboard_progress_bins_by_group.csv`: Billboard normalized progress-bin tables.
  - `classical_progress_bins_by_piece.csv`, `classical_progress_bins_by_collection.csv`, `classical_progress_bins_overall.csv`: classical normalized progress-bin tables.
  - `billboard_section_boundaries.csv`: parsed Billboard section boundaries.
  - `billboard_section_consonance_by_song.csv`, `billboard_section_consonance_by_group.csv`: Billboard section-level consonance tables.
  - `billboard_rock_*` and `billboard_non_rock_*`: section tables split by Rock and Non-rock.
  - `plots/*.png`: progress-bin and section-level plots.

`Q1.3_classical_modern_comparison.ipynb`, `Q2_consonance_over_time.ipynb`, `Q3_decade_variance_convergence.ipynb`, and `Q5_classification_model.ipynb` primarily store their final tables and plots in notebook outputs rather than writing additional CSV files.
