**Referral is growing fastest in percentage terms, and its upward trend is statistically significant. But this data only covers 4 weeks (March 2 to March 23), not a full quarter, so the evidence is thin.**

**What the numbers show** (linear fit of signups against week; n=4 per channel):

| Channel | Wk 1 → Wk 4 | Growth per week (absolute) | Growth per week (relative) | Trend p-value | R² |
|---|---|---|---|---|---|
| Referral | 87 → 151 (+74%) | +22.4 | **~21%** | 0.010 | 0.98 |
| Paid | 233 → 304 (+31%) | **+24.1** | ~9% | 0.009 | 0.98 |
| Organic | 412 → 401 (−3%) | −0.6 | ~0% | 0.94 | 0.00 |

**Which one is "fastest" depends on how you measure it:**
- **Relative growth:** referral is clearly ahead, at about 21% per week compared with about 9% for paid.
- **Absolute growth:** paid adds slightly more signups per week (+24 vs. +22). The two are essentially tied, because referral is starting from a much smaller number.
- **Organic** isn't growing. It's flat at around 400 per week.

**Is the trend meaningful?**
- Paid and referral each have a significant upward trend (p ≈ 0.01). Organic's change looks like noise (p = 0.94).
- I also checked whether referral is actually growing faster than paid, rather than both just growing. I used a Poisson regression where each channel gets its own growth rate. The difference was borderline significant: referral's weekly growth rate was 0.10 log-units higher than paid's, p = 0.04, with a 95% confidence interval of 0.004 to 0.20. The lower end of that range is close to zero, so the gap could be very small.

**Caveats:**
1. **4 data points per channel is very little.** Each trend test has only 2 degrees of freedom, so one unusual week could change the result. The p-values are technically valid but fragile.
2. **"Last quarter" doesn't match the data.** The file has only four weeks of March. If you have the full 13 weeks, rerunning this would give much more reliable answers.
3. **Percentage growth favors small channels.** Referral's 21% per week comes from a base of 87, and that rate won't continue as the channel grows.
4. **No seasonality or other factors are accounted for.** These numbers don't explain why things changed. Paid growth might just reflect a bigger ad budget, and referral growth might come from a promotion. These results show correlation over time, not cause.

**Bottom line:** Referral is the fastest-growing channel in relative terms, and paid and referral are both trending up with statistical support. Organic is flat. I'd want the full quarter of data before reallocating budget based on this.(.venv)