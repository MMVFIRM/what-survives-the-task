# What survives the task?

This bundle accompanies Richard A. Aragon’s manuscript on rule discovery, execution and strategy selection. The PDF and editable Markdown are at the top level. Figures are relative to that directory. The study materials are for author and reviewer inspection. This archive conveys no new redistribution license or public DOI.

## Verify and rebuild

1. In a fresh extraction run `sha256sum -c SHA256SUMS` before regenerating files.
2. Use Python 3.12 in a virtual environment and install the top-level requirements. For figures and the paper use the scripts below. These process saved trial records. They do not rerun historical training.
3. For original simulations, extract the desired archive in evidence to its own directory and follow its own README, software versions and protocol. Reproduction of all historical development gates would require additional original archives. Their individual reports and the geometric evidence manifest are provided.

```sh
python verify_costs.py
python check.py
python learning_checks.py
python plot_l000.py
python render.py
```

The PDF renderer treats each horizontal divider as a page break and equals-prefixed display lines as equations. It uses Lora, Inter and DejaVu Sans. Font locations are configured near the start of render.py. Substitution may change line breaks. Inspect page ends and the printed bottom coordinates after reflow. PDF metadata and system fonts may change bytes.

## Where to find the evidence

| Paper | Evidence and analysis |
|---|---|
| Table 1 and Part 2 | The geometric manuscript and R16 source archive contain Proposition 6, assumptions, evidence summaries and historical gate manifest. Gate000.zip, Gate010.zip and Gate031.zip cover the three weight programming anchors. The W031 package uses resampled player cohorts. |
| Table 2 and Part 3 | Unification_Gate001.zip. verify_costs.py checks the eight cost columns, the change-specific saving and the deployment ratio from supported recurring trials. See reuse_costs.csv. The reuse column counts raw probes, distinct from the number of candidate rules. |
| Tables 3–7 and Figures 1–2 | Unification_Gate002.zip includes both studies, the representative chess position and their protocols. check.py recomputes paired contrasts using seed 260018. Figure 2 and the interaction analysis are descriptive. The original intervals in Table 5 use original draws. |
| Table 8 and Figure 3 | Learning_Gate000_Source.zip includes the frozen primary test and fresh extended run. plot_l000.py reads both trial sets and updates the Static Return legend. |
| Tables 9–12 and Figure 4 | Learning_Gate001_Source.zip includes all arms, logged prefixes, choices, counterfactuals, original figure and fresh confirmation. learning_checks.py reconstructs chosen outcomes and equation (5) in selection_accounting.csv. verify_costs.py identifies the minimum panel mean among p20, p21 and p22. |
| Appendix A | The G series record is in the geometric manuscript. Gate000_Report.md through Gate030_Report.md and the Gate031 manuscript describe W. Historical Markdown may cite images from its original archive. |

Study-level names remain unchanged within original archives. In the navigation data, legacy means Earlier, novel means New and stress means Random. C is Fixed Return/Spread. H is Immediate Adaptive (hybrid). The post-primary simple rule is Distilled Return/Avoid-Loops. It was derived by a human from primary results and frozen before confirmation. It is not a formal equivalence certificate.
