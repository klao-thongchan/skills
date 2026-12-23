---
name: grocery-price-tracking
description: Use when tracking grocery prices over time.
---

# Grocery price tracking

Maintain a defensible, append-only record of grocery price observations and a reusable item alias catalogue inside the existing Obsidian folder designated for grocery-price tracking. Do not create top-level vault folders. Do not modify vault files unless the user has requested collection or analysis; creating or using this skill alone must not change vault data.

## Operational steps

1. Locate the existing grocery-price folder and its current schema before writing. If it cannot be identified, stop and ask; never create a new top-level folder. Keep observations append-only: correct errors by adding a clearly linked correction or superseding observation, not by silently rewriting history.
2. Capture one observation per item and purchase context. Record the source item name, observation date, country, currency, price, quantity and unit, source/evidence reference, and optional store, brand, and location. Preserve source wording and values exactly in source fields. Mark unknown values as unknown rather than guessing.
3. Maintain an item alias catalogue mapping observed names to a stable canonical item only when identity is supported. Preserve every alias and its provenance. Do not merge variants, sizes, grades, or brands merely because names look similar.
4. Normalize units only when the conversion is unambiguous and retain the original quantity/unit alongside the normalized value. Never infer package contents, edible weight, currency conversion basis, tax treatment, or comparable quality. If comparability is uncertain, keep records separate and label the limitation.
5. Before appending, detect exact duplicates using the same item/source identity, date, country, currency, price, quantity/unit, source, and optional context. Avoid adding an identical observation; report the duplicate instead. Similar values are not duplicates.
6. Analyze history from the CSV records, not from memory. Use deterministic Python for parsing, grouping, conversions, arithmetic, and trend calculations. Make scripts or calculations explicit and reproducible; retain full precision internally and round only for presentation.
7. For trends, compare only observations with defensible matching item identity, unit basis, currency, and context. Show dates, sample counts, and the comparison basis. Call out sparse, irregular, promotional, seasonal, package-size, quality, or source differences where relevant.
8. For cross-country inflation comparisons, distinguish observed local-currency price changes from inflation-adjusted or exchange-rate-adjusted comparisons. State the currency conversion source/date, inflation index/source/period, and method when used. Without these inputs, do not imply that raw prices are comparable or that grocery changes measure general inflation.
9. Verify each write by reading back the affected CSV/catalogue rows, checking required fields and duplicate status, and confirming existing history was not overwritten. For analysis, verify row counts, date/currency/unit filters, and calculations with a deterministic Python rerun.

## Minimum observation fields

Use the existing schema where present. Otherwise use CSV columns equivalent to:

`item_source_name, canonical_item_id, observed_at, country, currency, price, quantity, unit, normalized_quantity, normalized_unit, source, store, brand, location, notes`

Optional fields may be blank. Never replace raw source values with normalized values. Keep one row per observation and use ISO dates (`YYYY-MM-DD`) when the date is known precisely; preserve date precision/wording in notes if it is not.

## Reporting

Separate recorded facts, normalization, and interpretation. State coverage and caveats, including missing fields and non-comparable records. Do not fabricate sources, observations, conversions, equivalence, or explanations. A reported result must be reproducible from the stored CSV data and named assumptions.