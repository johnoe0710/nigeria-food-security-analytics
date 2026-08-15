# Regional Contributions to Food Security in Nigeria

## Executive Summary

**Data Analytics Portfolio Project — John O. Ezekiel**

### 1. Project Overview

This project investigates **regional contributions to food security in Nigeria** and examines the structural factors associated with food-security outcomes across production, trade, prices, and welfare.

The central research question is:

> **What are the regional contributions to food security in Nigeria, and what structural factors drive food security outcomes across production, trade, and welfare dimensions?**

The analysis integrates five interconnected data domains:

- Nigeria Living Standards Measurement Survey (LSMS) Wave 4
- FAOSTAT crop production and food-balance data
- UN Comtrade bilateral trade data
- National Bureau of Statistics (NBS) Nigeria retail food-price data
- World Bank World Development Indicators (WDI)

The analytical workflow covers raw-data ingestion and cleaning in Python and Excel, relational database engineering in SQLite, analytical querying in SQL, and interactive visualisation in Power BI across seven thematic dashboard pages.

---

## 2. Headline Indicators

| Indicator | Project finding |
|---|---|
| Composite Food Security Score | **77.2 / 100** average, 2010–2023 |
| National crop production | **+45%**, from 160 MT in 2010 to 232 MT in 2022 |
| Caloric supply | **2,520 kcal/capita/day** in 2022 |
| Food import bill | **USD 9.57 billion** in 2022 |
| Undernourishment | **18.7%** in 2022; **19.9%** latest WDI estimate for 2023 |
| Leading crop by household adoption | **Maize**, over 69,000 survey households |
| Leading state in survey harvest volume | **Kano**, approximately 22 million kg |

The project records both 18.7% for 2022 and 19.9% for 2023; these figures are not interchangeable and are reported with their respective years.

---

## 3. Findings by Food-Security Dimension

### Availability

Caloric supply remained above the FAO reference minimum of 2,100 kcal/capita/day across the analysed period. The project records a peak of approximately 2,563 kcal/capita/day in 2014 and approximately 2,470 kcal/capita/day in 2023.

This indicates that aggregate national food-energy availability does not, by itself, explain the deterioration in the project's welfare indicators.

### Self-Sufficiency and Imports

Nigeria's food import bill exceeded USD 9.5 billion in 2022. Cereals, particularly wheat, account for more than half of import value in the project's analysis, with wheat import dependency exceeding 90%.

Across 2010–2023, cereals account for the largest cumulative import value, followed by sugars and sugar confectionery.

Brazil and the United States are identified as the largest food-import partners by value, followed by Canada, the Russian Federation, and China.

### Welfare

Undernourishment increased from 10.4% in 2010 to 18.7% in 2022, with the latest WDI estimate used in the project reaching 19.9% in 2023.

This deterioration occurred during a period in which national crop production was also increasing.

### Composite Food-Security Score

The project-specific composite score averages **77.2/100 across 2010–2023** and shows a declining trend after 2019. The project associates the deterioration primarily with worsening welfare conditions and higher import dependence.

The composite score is an **analytical construct developed for this project**, not an official Nigerian or international food-security index.

---

## 4. Production and Regional Findings

National crop production increased by approximately 45%, from 160 million tonnes in 2010 to 232 million tonnes in 2022.

At the survey level, maize was present in more Nigerian farming households than any other crop, with more than 69,000 households, followed by cassava, sorghum, and cowpeas.

North-Central and North-West states dominate total harvest volumes in the LSMS analysis. Kano leads the state-level survey harvest ranking at approximately 22 million kg, followed by Benue, Kaduna, and Bauchi.

The project also identifies distinct regional agricultural specialisation. South-South and South-West states contribute significantly through permanent crops such as plantain, cocoa, oil palm, and cocoyam.

An important production finding is that the increase in national production appears to be driven primarily by **area expansion rather than yield intensification**. Cereal yields remain relatively flat, indicating that production growth should not automatically be interpreted as productivity growth.

---

## 5. Trade and Import-Dependency Findings

Cereals account for more than USD 61 billion in cumulative import value across 2010–2023 in the project's trade analysis. Sugars and sugar confectionery rank second at approximately USD 24 billion.

The annual food import bill reached approximately USD 10.3 billion in 2012 and exceeded USD 9.5 billion again in 2022.

The project identifies the 2012 import spike alongside the severe flood event affecting Nigerian farmland and uses the relationship as evidence of how domestic production shocks can coincide with increased import dependence.

The analysis also highlights exposure to international supply-chain conditions. The Russia–Ukraine conflict period coincided with increased Nigerian food-price pressure in the project's analysis.

A critical data limitation was identified in UN Comtrade: `net_weight_kg` was zero for all 3,997 Nigerian import records examined. The project therefore uses `trade_value_usd` as its primary trade metric and documents this as a methodological limitation.

---

## 6. Food Prices and Access

Nigeria's food Consumer Price Index increased substantially over the long run, from a base of approximately 20 in 1995 to more than 633 by 2023 in the analysed series.

Food-price inflation accelerated from 2020 onward. The project associates this period with COVID-19 supply-chain disruption, naira devaluation, and global commodity-price shocks.

South-South states including Akwa Ibom, Cross River, and Rivers recorded some of the highest average retail food prices in the analysed data.

The project also identifies substantial commodity-level price differences, with Titus frozen fish recording the highest average price among the analysed commodities at approximately ₦1,091/kg.

These findings provide the price and access dimension needed to interpret national production statistics alongside household food-security outcomes.

---

## 7. The Food-Security Paradox

The central analytical finding of the project is the contrast between **rising aggregate production and worsening welfare indicators**.

National crop production increased by approximately 45% between 2010 and 2022, while undernourishment increased from 10.4% to 18.7% over the same period. The latest WDI estimate used in the project is 19.9% for 2023.

At the same time, caloric supply remained above the project's FAO reference threshold.

The evidence therefore challenges a simple interpretation of food security based only on aggregate production or food-energy availability. Within the scope of this analysis, the divergence points toward the importance of **economic access, prices, distribution, import exposure, and welfare conditions**.

This is an interpretation of the combined evidence, not a causal identification exercise. The project does not claim that any single factor independently caused the observed increase in undernourishment.

---

## 8. Analytical Architecture

The project follows an end-to-end analytical workflow:

**Raw Data → Cleaning & Standardisation → Staging → SQLite Database → SQL Analytics → Power BI → Executive Reporting**

The public repository documents the pipeline, analytical SQL, database architecture, methodology, and dashboard evidence.

The seven Power BI pages are:

1. National Overview
2. Regional Production Analysis
3. Crop Analysis
4. Import Dependence
5. Trade Sourcing
6. Food Prices & Access
7. Food Security Summary

---

## 9. Key Limitations

Several limitations are important when interpreting the results:

- The LSMS analysis is based on the 2018–2019 survey wave and should not be treated as an annual production time series.
- Different datasets cover different periods; not every indicator represents the same temporal window.
- UN Comtrade `net_weight_kg` was unavailable for the analysed Nigerian import records, so trade value was used instead.
- Nigeria CPI series contain different base-year regimes; year-on-year direction is more appropriate than direct comparison of absolute index levels across distant base-year periods.
- The composite food-security score is a project-specific analytical construct and is not an official index.
- The analysis is primarily descriptive and diagnostic. Observed relationships should not automatically be interpreted as causal effects.

---

## 10. Conclusion

The analysis shows why Nigeria's food-security position cannot be assessed from production statistics alone.

The country recorded substantial growth in national crop production and maintained caloric availability above the reference minimum, yet the project's welfare indicators deteriorated and food imports and prices remained significant pressures.

The evidence therefore supports a broader food-security perspective that considers **availability, self-sufficiency, economic access, welfare, trade exposure, and regional distribution together**.

The project consequently identifies areas for further policy and analytical attention, including market infrastructure, post-harvest loss reduction, targeted social protection, and import substitution for highly import-dependent commodities such as wheat and sugar.

These are policy implications derived from the project's combined evidence; they are not presented as causal estimates.

---

## 11. Technical Stack

- **Python** — data cleaning and pipeline development
- **Excel / Power Query** — data preparation and staging
- **SQLite** — relational database engineering
- **SQL** — analytical queries and derived views
- **Power BI** — data modelling, DAX measures, visual analytics, and dashboard development

The project demonstrates data engineering, analytical SQL, relational modelling, dashboard development, data storytelling, and evidence-based interpretation.
