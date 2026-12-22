# Hotel bookings and weekend demand

Should a hotel expand weekend family services, target direct bookers with weekend offers or price rooms by length of stay? In **1,000 bookings from 2015–2017**, I found little support for any of these rules. A larger operational difference appeared in cancellations. The city hotel lost **39.3%** of bookings to cancellations, compared with **27.4%** at the resort.

[Read the complete case study](docs/case-study.md) · [Recalculate the tests](verify.py) · [Inspect the aggregate data](summary.json)

**My role** — I completed this study independently. I proposed business questions, compared them with alternatives, defined the booking-level measures, checked assumptions and interpreted the results. I used ChatGPT and Copilot for discussion, code support and a draft data dictionary. My original reflection is included in the case study.

## Which decisions does the sample support?

| Decision | Evidence | Implication |
|---|---|---|
| Add weekend family capacity | Weekend arrivals averaged 0.1015 children and babies per booking, versus 0.1008 on weekdays. Welch’s p = 0.9802. | Check occupancy by season and room type before adding weekend staff. |
| Target direct bookings | Weekend arrivals accounted for 34 of 124 direct bookings (27.4%) and 232 of 876 others (26.5%). The 95% interval for the difference spans −7.44 to +9.31 percentage points. | The observed 0.94-point gap gives little reason to target direct bookers alone. |
| Offer stay-length discounts | Across 990 positive-length stays, the estimated daily rate rose by 0.10 units per additional night. The 95% interval spans −1.14 to +1.34. | Test pricing within comparable seasons, room types and hotels before setting a rule. |

### Where to investigate first

The city hotel recorded 267 cancellations in 679 bookings and the resort 88 in 321. No-shows are counted separately. I would check lead time, channel and deposit policies before changing inventory buffers. The two hotels may differ in guest mix and seasonality.

![Canceled, checked-out and no-show shares within the city and resort hotels.](figures/status.png)

### Why length alone is a weak pricing signal

The fitted line is nearly flat. Residual spread varies and the upper tail departs from normality. The conventional confidence interval is exploratory. An aggregate fit can miss patterns within individual hotels.

![Planned stay length versus daily rate, residuals and a normal quantile plot.](figures/stay.png)

## Reproduce the estimates

Use Python 3.12 in a virtual environment.

```bash
python -m pip install -r requirements.txt
python verify.py
```

The script recovers the cancellation shares, Welch test, two-proportion z-test and simple regression from counts and sums. Expected two-sided p-values are 0.980189, 0.825389 and 0.873699. The script checks those values. The original figures and diagnostics require booking-level data and are preserved in the reading edition.

## Data and credits

I analyzed a course sample with 32 fields derived from [Hotel Booking Demand](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand). The unit is a booking, including canceled reservations. Weekend means a Saturday or Sunday arrival. The original dataset is documented by [Antonio, de Almeida and Nunes (2019)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6297060/). This repository contains my report and plots plus an AI-assisted verification script. The course file and submission notebook remain private. Author: Zhixuan Qian.
