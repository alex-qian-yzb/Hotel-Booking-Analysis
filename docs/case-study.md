# Hotel Booking Case Study

*Zhixuan Qian · [Project overview](../README.md)*

This reading edition retains the analysis, figures and reflection from my final notebook. The original data and assignment code remain private. [Recompute the tests from aggregates](../verify.py).

## Part I — Exploratory Data Analysis

### 1.1 Background and General Information

This case study analyses the `hotel_bookings_n1000.csv` file provided for this assignment, based on the Hotel Booking Demand dataset. The file contains 1,000 booking records and 32 variables, covering arrival years from 2015 to 2017. Each row represents one booking rather than one individual guest.

The data includes bookings for a City Hotel and a Resort Hotel. It records arrival dates, booking lead times, planned stays, guest numbers, booking channels, average daily rates, and reservation outcomes. These details can help hotel managers understand booking demand, plan resources, and manage the uncertainty associated with cancellations.

Data source: https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand

| Column | Meaning |
|---|---|
| `hotel` | Hotel type: `Resort Hotel` or `City Hotel`. |
| `is_canceled` | Binary indicator: `1` = booking canceled; `0` = not canceled. |
| `lead_time` | Number of days between booking entry and arrival. |
| `arrival_date_year` | Year of arrival. |
| `arrival_date_month` | Month of arrival. |
| `arrival_date_week_number` | Week number of the arrival date. |
| `arrival_date_day_of_month` | Day of the month of arrival. |
| `stays_in_weekend_nights` | Number of Saturday and Sunday nights stayed or booked. |
| `stays_in_week_nights` | Number of Monday–Friday nights stayed or booked. |
| `adults` | Number of adults. |
| `children` | Number of children. |
| `babies` | Number of babies. |
| `meal` | Meal-package category: `BB` = bed and breakfast; `HB` = half board; `FB` = full board; `SC`/`Undefined` = no meal package. |
| `country` | Guest’s country of origin, represented by a country code. |
| `market_segment` | Market-segment category; `TA` means travel agents and `TO` means tour operators. |
| `distribution_channel` | Booking distribution-channel category; `TA` means travel agents and `TO` means tour operators. |
| `is_repeated_guest` | Binary indicator: `1` = repeated guest; `0` = not a repeated guest. |
| `previous_cancellations` | Number of the customer’s previous bookings canceled before this booking. |
| `previous_bookings_not_canceled` | Number of the customer’s previous bookings not canceled before this booking. |
| `reserved_room_type` | Anonymized code for the room type reserved; the source does not provide the code-to-type mapping. |
| `assigned_room_type` | Anonymized code for the room type assigned; it may differ from the reserved type. |
| `booking_changes` | Number of booking changes or amendments from the time the booking was entered in the PMS until check-in or cancellation. |
| `deposit_type` | Deposit category: `No Deposit`, `Non Refund`, or `Refundable`. |
| `agent` | Travel-agency ID, not a count. A blank/NULL value means not applicable (for example, no travel agent). |
| `company` | ID of the company/entity that made or paid for the booking, not a count. A blank/NULL value means not applicable. |
| `days_in_waiting_list` | Number of days the booking was on the waiting list before confirmation. |
| `customer_type` | Booking category: `Contract`, `Group`, `Transient`, or `Transient-Party`. |
| `adr` | Average daily rate: lodging transactions divided by total staying nights. The source does not specify the currency. |
| `required_car_parking_spaces` | Number of car-parking spaces required. |
| `total_of_special_requests` | Number of special requests made by the customer. |
| `reservation_status` | Last reservation status: `Canceled`, `Check-Out`, or `No-Show`. |
| `reservation_status_date` | Date when the last reservation status was set. |

### Data Shape and Missing Values

```text
Rows, columns: (1000, 32)

Missing values:
hotel                               0
is_canceled                         0
lead_time                           0
arrival_date_year                   0
arrival_date_month                  0
arrival_date_week_number            0
arrival_date_day_of_month           0
stays_in_weekend_nights             0
stays_in_week_nights                0
adults                              0
children                            0
babies                              0
meal                                0
country                             2
market_segment                      0
distribution_channel                0
is_repeated_guest                   0
previous_cancellations              0
previous_bookings_not_canceled      0
reserved_room_type                  0
assigned_room_type                  0
booking_changes                     0
deposit_type                        0
agent                             138
company                           942
days_in_waiting_list                0
customer_type                       0
adr                                 0
required_car_parking_spaces         0
total_of_special_requests           0
reservation_status                  0
reservation_status_date             0
dtype: int64
```

The dataset contains 1,000 booking records and 32 variables. Missing values occur in three columns: country (2 records, 0.2%), agent (138 records, 13.8%), and company (942 records, 94.2%). All other columns have no missing values.

According to the original data documentation, missing agent and company values indicate that these fields are not applicable. These records are therefore retained. Missing country values will be handled only if country is used in an analysis; no rows are removed at this stage.

### Categorical Variables

| Hotel | Count | Percentage (%) |
| --- | --- | --- |
| City Hotel | 679 | 67.9 |
| Resort Hotel | 321 | 32.1 |

| Reservation status | Count | Percentage (%) |
| --- | --- | --- |
| Check-Out | 633 | 63.3 |
| Canceled | 355 | 35.5 |
| No-Show | 12 | 1.2 |

### 1.2 Numerical Descriptive Statistics

| Index | count | mean | std | min | 25% | 50% | 75% | max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| lead_time | 1000.0 | 108.15 | 111.14 | 0.0 | 17.00 | 72.0 | 172.00 | 622.0 |
| adr | 1000.0 | 101.77 | 46.84 | 0.0 | 70.96 | 96.0 | 124.36 | 367.0 |
| total_nights | 1000.0 | 3.33 | 2.32 | 0.0 | 2.00 | 3.0 | 4.00 | 21.0 |

#### Outlier Check

| Index | Variable | Lower fence | Upper fence | Flagged values | Percentage (%) |
| --- | --- | --- | --- | --- | --- |
| 0 | lead_time | -215.50 | 404.50 | 23 | 2.3 |
| 1 | adr | -9.14 | 204.47 | 35 | 3.5 |
| 2 | total_nights | -1.00 | 7.00 | 39 | 3.9 |

### 1.3 Exploratory Data Visualization

#### Booking Lead Time

![Lead time distribution](../figures/lead-time.png)

**Interpretation:** Lead times are right-skewed. The mean is 108.15 days, above the median of 72 days, while some bookings are made more than a year ahead. Half of bookings have lead times between 17 and 172 days. Hotels therefore need to accommodate both short-notice demand and advance planning when forecasting bookings.

#### Average Daily Rate by Hotel Type

![Daily rates by hotel type](../figures/adr.png)

**Interpretation:** City Hotel has a higher median ADR than Resort Hotel in this sample, although their distributions overlap substantially. Resort Hotel has a wider middle range and both hotel types have high-rate outliers. These differences can inform hotel-specific pricing reviews, but room type, season, and customer mix may also contribute. The comparison does not establish differences in profitability.

#### Reservation Status by Hotel Type

![Reservation status within each hotel type](../figures/status.png)

**Interpretation:** Canceled bookings account for approximately 40% of City Hotel records and 27% of Resort Hotel records. Check-Out is the largest category in both hotels, and No-Show is relatively uncommon. The bars show percentages within each hotel, allowing comparison despite different sample sizes. City Hotel may warrant closer investigation of booking loss and inventory uncertainty. These observed differences do not establish their causes.

## Part II — Research Questions and Statistical Analysis

### 2.1 My Initial Research Questions

From my initial five ideas, I selected the following three preliminary questions (original ideas 1, 2, and 4).

1. **Are there more children and babies in bookings arriving at weekends?** Understanding family demand could help the hotel strengthen weekend services and consider family packages. Arrival-date fields, `children`, and `babies` make a weekend–weekday comparison possible using a two-sample mean comparison.
2. **Are direct bookings more likely to be for weekends?** I thought this could help the hotel plan weekend offers. My initial explanation was that direct weekend guests might have urgent needs and be less price-sensitive. The data can compare weekend-arrival proportions using arrival dates and `distribution_channel`, although this comparison alone cannot verify urgency or price sensitivity.
3. **Is waiting-list time related to booking cancellation?** This could help hotels understand booking loss and improve confirmation procedures. The variables are `days_in_waiting_list` and `is_canceled`. Welch’s two-sample t-test could compare mean waiting days between canceled and non-canceled bookings, with careful interpretation because many bookings have zero waiting days.

I also considered repeat guests and satisfaction, parking requirements and location, and room price in relation to cancellation. The dataset has no satisfaction or parking-location measure. I chose waiting-list time as my third preliminary question because it could help investigate lost bookings. Possible responses include faster confirmation and clearer progress updates. My initial suggestion of cancellation fees would require a separate evaluation.

### 2.2 Three Questions Independently Proposed by AI

**Prompt used (translated and condensed from my request):**

> Independently propose three research questions for my assigned Hotel Booking dataset, without basing them on my earlier questions. For each, explain the business relevance, required variables, and suitable methods from this course. Record the prompt and three questions. I will compare them and decide the final three questions.

#### AI Question 1 — Cancellation Proportions by Hotel Type

Is the population proportion of canceled bookings the same for City Hotel and Resort Hotel?

**Business relevance:** A difference can help managers understand hotel-specific booking uncertainty and plan inventory and cancellation-management priorities.

**Variables and feasibility:** `hotel` identifies the two groups, and `is_canceled` provides a binary outcome. Report group counts and proportions and clarify how this indicator relates to the recorded reservation statuses.

**Possible course method:** A two-sample z-test for proportions, subject to checking group success and failure counts. Report the difference in sample proportions and, where appropriate, its confidence interval. Hotel type is observational, so the analysis concerns association.

#### AI Question 2 — Average Daily Rate by Hotel Type

Is the population mean ADR different between City Hotel and Resort Hotel?

**Business relevance:** Comparing average rates can provide context for pricing and hotel positioning. This is a comparison of per-booking ADR and does not directly measure total revenue or profitability.

**Variables and feasibility:** `hotel` and `adr` are available. Examine group sizes, skewness, zero values, and extreme rates before analysis. Clearly state whether the analysis includes all bookings or a specified subset.

**Possible course method:** Welch's independent two-sample t-test, with group means, the estimated mean difference, and a confidence interval. Its suitability depends on the observed group distributions and assumptions.

#### AI Question 3 — Planned Stay Length and Average Daily Rate

Is planned stay length linearly associated with ADR?

**Business relevance:** This can help the hotel understand how nightly rates vary across shorter and longer planned stays and provide a basis for investigating length-of-stay offers.

**Variables and feasibility:** Calculate `total_nights` as `stays_in_weekend_nights + stays_in_week_nights` and use `adr`. Inspect zero-night bookings, extreme values, and a scatterplot before choosing the analysis sample.

**Possible course method:** Pearson correlation and/or simple linear regression of ADR on planned stay length. Assess whether a linear description is appropriate. If fitted, interpret the slope in ADR units per additional planned night, report uncertainty and model fit, and avoid causal claims.

### 2.3 Comparison and Final Selection

The following three questions were selected after comparing my initial ideas with the AI suggestions.

| Final research question | Origin | Business relevance | Variables and method | Reason for selection |
|---|---|---|---|---|
| Do weekend-arrival bookings differ from weekday-arrival bookings in their mean number of children and babies? | My original idea, refined through discussion. | Helps plan weekend family services and consider family packages. | Arrival-date fields, `children`, and `babies`. Welch’s two-sample t-test. | The variables are available, and comparing means addresses a practical family-service planning question. |
| Does the proportion of weekend arrivals differ between direct bookings and bookings through other distribution channels? | My original idea, refined through discussion. | Helps plan channel-specific weekend offers and staffing. | Arrival-date fields and `distribution_channel`. Two-proportion z-test. | Comparing within-channel proportions accounts for different booking volumes and examines channel-specific arrival patterns. |
| Is planned stay length linearly associated with ADR? | AI-proposed question, selected by me. | Helps understand nightly-rate patterns across shorter and longer stays and informs consideration of length-of-stay offers. | `total_nights`, calculated from the two stay-night fields, and `adr`. Simple linear regression. | Both variables are available. A scatterplot and regression can assess the direction and strength of the linear association. |

### Statistical Analysis

The significance level is 0.05 and tests are two-sided. Missing child counts are retained as missing rather than treated as zero. The observational comparisons assume independent bookings. The sample's selection mechanism limits generalization to other hotels and periods.

```text
Bookings with invalid arrival dates: 0
```

#### Research Question 1 — Weekend Arrivals and Children

Do weekend-arrival bookings differ from weekday-arrival bookings in their mean number of children and babies?

**Business relevance:** This can support weekend family-service planning and the evaluation of family packages.

**Method:** Welch's two-sample t-test using arrival dates and `children + babies`. H0: the population means are equal. H1: they differ. Weekend means Saturday or Sunday arrival. All cancellation statuses are included, so the comparison describes scheduled arrivals.

$$t=\frac{\bar{x}_1-\bar{x}_2}{\sqrt{s_1^2/n_1+s_2^2/n_2}}.$$

| Index | Group | Sample size | Mean | Median | Standard deviation |
| --- | --- | --- | --- | --- | --- |
| 0 | Weekend arrival | 266 | 0.1015 | 0.0 | 0.3800 |
| 1 | Weekday arrival | 734 | 0.1008 | 0.0 | 0.4021 |

```text
Difference (Weekend arrival minus Weekday arrival): 0.0007 children/babies per booking
95% CI: [-0.0536, 0.0550] children/babies per booking
Welch t = 0.0248, df = 494.36, p = 0.980189
Fail to reject H0.
```

**Business interpretation:** Weekend arrivals have a mean of 0.1015 children and babies per booking (n = 266), compared with 0.1008 for weekday arrivals (n = 734). The difference is 0.0007, with a 95% confidence interval from -0.0536 to 0.0550. Welch's t = 0.0248 and p = 0.980189, so H0 is not rejected at 0.05. The observed difference is very small and the data provide insufficient evidence of a population mean difference. This does not support allocating substantially more family resources solely on the basis of weekend arrival. Most bookings have no accompanying children or babies, making this a sparse, skewed count outcome. Although both groups are large, Welch's t-test relies on an approximate sampling distribution for the mean difference. Its result should therefore be interpreted cautiously alongside the group summaries and confidence interval. The observational sample also limits generalization. These are planned arrivals, including canceled bookings.

#### Research Question 2 — Direct Bookings and Weekend Arrivals

Does the weekend-arrival proportion differ between direct bookings and other booking channels?

**Business relevance:** This can support channel-specific weekend offers and staffing. Urgency and price sensitivity need additional evidence.

**Method:** A two-proportion z-test using `distribution_channel` and the scheduled arrival date, after checking group counts. H0: the population proportions are equal. H1: they differ.

$$z=\frac{\hat p_1-\hat p_2}{\sqrt{\hat p(1-\hat p)(1/n_1+1/n_2)}},\quad\hat p=\frac{x_1+x_2}{n_1+n_2}.$$

The approximate 95% confidence interval uses the unpooled standard error.

| Index | Group | Outcome = 1 | Outcome = 0 | Sample size | Percentage (%) |
| --- | --- | --- | --- | --- | --- |
| 0 | Direct | 34 | 90 | 124 | 27.42 |
| 1 | Other channels | 232 | 644 | 876 | 26.48 |

```text
Difference (Direct minus Other channels): 0.94 percentage points
Approximate 95% CI: [-7.44, 9.31] percentage points
Two-sided z-test: z = 0.2206, p = 0.825389
Large-sample count check: True
Fail to reject H0.
```

**Business interpretation:** Weekend arrivals represent 34/124 = 27.42% of direct bookings and 232/876 = 26.48% of other-channel bookings. The difference is 0.94 percentage points, with an approximate 95% confidence interval from -7.44 to 9.31 percentage points. The two-sided z-test gives z = 0.2206 and p = 0.825389. H0 is not rejected, and the data provide insufficient evidence that the population proportions differ. All four outcome counts exceed 10. The interval permits differences in either direction, so the result does not establish equivalence. Channel-specific weekend promotion should be evaluated using further customer and booking evidence. The result does not verify urgency or price sensitivity.

#### Research Question 3 — Planned Stay Length and ADR

Is planned stay length linearly associated with ADR?

**Business relevance:** This can help hotels understand nightly-rate patterns across shorter and longer stays and consider length-of-stay offers.

**Method:** Simple linear regression with ADR as the outcome and total planned nights as the predictor. Include all reservation statuses, retain zero ADR values, and exclude zero-night bookings and missing or non-finite values. This describes booked rates and planned stays. Inspect the scatterplot and residual plots for linearity, unusual observations, and unequal residual variation.

$$ADR_i=\beta_0+\beta_1\,total\_nights_i+\varepsilon_i.$$

H0: $\beta_1=0$. H1: $\beta_1\ne0$. The slope test uses $t=b_1/SE(b_1)$ with $n-2$ degrees of freedom. Report the slope, its 95% confidence interval, p-value, and $R^2$. Standard inference assumes independent errors, constant error variance, and appropriate error distribution. Hotel type, season, and other factors may confound the association.

```text
Regression sample size: 990
Records excluded: 10
Intercept = 102.4635
Slope = 0.1007 ADR units per additional planned night
Slope standard error = 0.6333
Slope 95% CI = [-1.1421, 1.3436]
t = 0.1590, df = 988, two-sided p = 0.873699
Pearson r = 0.0051, R-squared = 0.0000
Fail to reject H0.
```

![Planned stay and daily rate with regression diagnostics](../figures/stay.png)

**Business interpretation:** The regression uses 990 bookings after excluding 10 zero-night records. The fitted equation is predicted ADR = 102.4635 + 0.1007 × total planned nights. The slope's 95% confidence interval is [-1.1421, 1.3436], with t = 0.1590 and p = 0.873699. H0 is not rejected. Pearson r = 0.0051 and R-squared rounds to 0.0000, indicating essentially no linear explanatory power in this sample. Planned stay length alone provides little basis for predicting ADR or setting length-of-stay discounts. The residual plot suggests changing spread, and the Q–Q plot shows departures from normality, particularly in the upper tail. Consequently, the conventional standard error, confidence interval, and p-value may be affected by violations of the regression assumptions. Treat this model as an exploratory linear summary. The near-zero sample slope and R-squared indicate little linear predictive value here, but do not rule out nonlinear patterns or relationships within hotel types. Robust inference or a richer model would require additional analysis. Hotel type, season, and room characteristics could also affect rates, and the fitted relationship does not establish a causal pricing effect.

## Part III — Human–AI Partnership Reflective Essay

Before this course, I had studied basic Python during my undergraduate degree, but my knowledge was mainly introductory. I understood some concepts without feeling confident about applying them independently. After applying to the ORBS programme, I decided to move towards data analysis and recognised that Python would be an important skill for that transition.

During an internship, my company provided access to Claude. I explored “vibe coding” and used AI to build a workspace that automated much of my repetitive data-updating work. Through repeated instructions and debugging, I developed a tool that saved considerable time. I was impressed, but I also felt uncomfortable because tasks that had previously required my effort could now be automated. This made the possibility of being replaced by technology feel personal.

I still believe learning Python is necessary. For beginners, understanding basic syntax, data structures, and analytical logic provides a foundation for working effectively with AI. People outside data analysis can also benefit from generating useful tools. However, the user needs to decide what the tool should accomplish and evaluate whether it works correctly. This course reinforced the importance of having my own ideas before requesting assistance. Otherwise, it is easy to accept a generic analysis without understanding why it fits the data.

My approach to collaboration also changed. Initially, I preferred asking AI to write code directly and then running it. The results did not always match what I wanted, and repeated revisions consumed time and usage allowances. I gradually adopted a more deliberate process. I examined the data, explained my intentions, reviewed the proposed structure, and then added or approved the code. I found this more efficient because I could identify misunderstandings before they spread through the notebook.

Before this course, I had limited experience using an integrated development environment. GitHub Codespaces initially involved unfamiliar steps. One practical difficulty was understanding the difference between saving a notebook, committing changes, and synchronising them with GitHub. When an updated notebook was added remotely, my local changes prevented a pull. I learned to preserve those changes before retrieving the newer version. This experience showed me that managing files and versions is part of completing a data project.

The notebook interface was particularly useful. It allowed me to place explanations, code, tables, and figures together and run the analysis in sections. I could connect a result to the code that produced it and revise the interpretation nearby. Keeping the project in a repository also made it easier to return to my work.

One working belief I tested concerned the meaning of “weekend.” I initially assumed that code identifying bookings with weekend nights would answer my question about weekend arrivals. On reviewing the condition `stays_in_weekend_nights > 0`, I realised that it measured whether a planned stay included a Saturday or Sunday night. A Friday arrival could therefore be classified as a weekend stay. This check led me to revise the code to construct the arrival date and identify Saturday and Sunday arrivals. The distinction mattered because my question concerned the timing of arrival, and using the wrong grouping would have answered a different question.

I used both Copilot and ChatGPT, with ChatGPT providing much of the detailed discussion. I asked Copilot to produce an English data dictionary explaining all 32 fields, including units, category codes, and identifiers. One specific Copilot suggestion I evaluated was its draft data dictionary. I checked the field names against the CSV and reviewed distinctions such as agent and company identifiers being codes rather than quantities. The generated table was initially displayed as Markdown source. I checked how it appeared in a Markdown cell and retained the table after rendering it correctly. This taught me to review both meaning and presentation before including generated material in the report.

Overall, AI increased my speed and made unfamiliar coding tasks more approachable. My confidence became more grounded when I could explain the variables, grouping rules, and outputs myself. The most valuable improvement was learning to question suggestions and make decisions that reflected my own analytical purpose.

## Part IV — References

- [Hotel Booking Demand dataset](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand)
- [Hotel booking demand datasets — original data documentation](https://pmc.ncbi.nlm.nih.gov/articles/PMC6297060/)
