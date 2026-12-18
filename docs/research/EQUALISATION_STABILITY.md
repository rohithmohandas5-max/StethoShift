# Equalisation stability | SYNTHETIC, post hoc

Run `python -m tools.equalisation8` from the project environment with the original fresh and extend logs. It verifies stored trial digests through tools.summary8. See [aggregate results](../../examples/synthetic/equalisation8.json) for full precision. These ten realizations vary generated waveforms for the same 49 development identities (35 positive, 14 negative). Keep all ten. No independent patient replication or confirmatory test.

Gain is phone Brier minus equalised Brier. LOO is the mean gain excluding this row. Sensitivity and specificity changes are equalised minus raw at 0.5. The cached class marginals permit bounds on changes in individual decisions. For each class of size n with x and y correct before and after, sum the class minima |x-y| and maxima min(x+y,2n-x-y). The exact paired switches require joint decisions.

Seed | Raw | EQ | Gain | LOO | Positive raw to EQ | Possible switches | Sens change | Spec change
---|---|---|---|---|---|---|---|---
801|.18447|.18899|-.00452|.06171|36 to 39|3-23|+.057|-.071
802|.18945|.18117|.00828|.06029|37 to 39|2-22|+.057|0
803|.20348|.14995|.05353|.05526|33 to 41|8-24|+.229|0
804|.19441|.19095|.00347|.06083|39 to 40|1-19|+.029|0
805|.27858|.16950|.10908|.04909|19 to 44|25-33|+.457|-.643
806|.42852|.18812|.24040|.03450|4 to 47|43-45|+.857|-.929
807|.17850|.17943|-.00093|.06132|40 to 45|5-13|+.114|-.071
808|.31363|.16840|.14523|.04508|19 to 42|23-33|+.543|-.286
809|.18362|.20304|-.01941|.06337|44 to 31|13-23|-.229|+.357
810|.11483|.09903|.01580|.05946|40 to 38|2-16|0|+.143

Mean gain .05509149, median .01203909, seven improvements. Seed 806 supplied 43.64% of net gain. Together 806, 808 and 805 supplied 89.80%. Largest deterioration .01941 at 809. Raw beat the .20472683 training-prevalence predictor seven times, equalised ten times. Brier improvement can accompany a substantial loss of specificity. Several severe failures dominate the average. Retain equalisation as a comparator pending physical evidence and protocol review.
