# Query checks

Tick these before a result leaves your screen. `scripts/lint_sql.py` finds known bad habits in the text. These need the schema, a one day run or a look at the rows. Record each id as `pass`, `fail`, `na` or `unchecked`, with the query's name and the day tested.

## Contents
Question Q1 to Q5. Data D1 to D8. Grain G1 to G7. Fields F1 to F8. Orders O1 to O5. Cost C1 to C5. Result R1 to R7. By request.

## Question
- [ ] **Q1. Unit, scope and dates are in one sentence.** Fault, "conversions by channel". Fix, "orders, once for each id, by session channel, 1 to 28 November".
- [ ] **Q2. SQL is needed.** Fault, the interface answers it in a minute. Fix, use that.
- [ ] **Q3. The dates are after the link date.** Fault, empty early months read as zero. Fix, state the first day held.
- [ ] **Q4. The figure to match is written down first.** Fault, looked up afterwards until one fits. Fix, name the report before running.
- [ ] **Q5. The reader's word is the query's word.** Fault, "users" for two counts. Fix, say which id is counted.

## Data
- [ ] **D1. Every day in the range is there.** Run the missing days query. Fault, two thin days. Fix, name them or move the range.
- [ ] **D2. Today is not counted twice.** Fault, daily and intraday tables both match the wildcard. Fix, close the suffix range on full days.
- [ ] **D3. The last three days are left out.** Fault, a late change moves the figure tomorrow. Fix, end earlier.
- [ ] **D4. The schema was read on the oldest table in the range.** Fault, a newer field is empty there. Fix, shorten the range or use the older field with a note.
- [ ] **D5. Hostnames are limited.** Fault, staging and test shops are inside. Fix, a list of live hosts.
- [ ] **D6. Tag changes inside the range are known.** Fault, an event was renamed on the tenth. Fix, read both names.
- [ ] **D7. Events with no person id are counted.** Fault, dropped in silence by a distinct count. Fix, show their share beside the result.
- [ ] **D8. Staff and bots are treated as in the interface.** Fault, more sessions than the report. Fix, the same exclusions, or a line that says so.

## Grain
- [ ] **G1. The first step has one row for each thing counted.** Test it, rows against distinct keys. Fault, they differ. Fix, group again.
- [ ] **G2. The session key holds both ids.** Fault, the session number alone. Fix, join it to the person id.
- [ ] **G3. No key turns null.** Fault, one empty part empties the whole key. Fix, filter or fill, and count what was dropped.
- [ ] **G4. Unnested rows are not counted as events.** Fault, totals many times too high. Fix, a small `SELECT` for the value.
- [ ] **G5. Each join was tested for growth.** Row count before and after. Fault, more rows. Fix, one row for each key on the right side.
- [ ] **G6. A session has one source.** Fault, it appears under two. Fix, one rule, written in a comment.
- [ ] **G7. Rates are made from added counts.** Fault, an average of daily rates. Fix, add, then divide.

## Fields
- [ ] **F1. Each parameter's type came from the inventory query.** Fault, guessed, so all null. Fix, read the filled value field.
- [ ] **F2. Parameters stored as two types are read as both.** Fault, half the rows missing since a tag change. Fix, `COALESCE` with a cast.
- [ ] **F3. Null, empty text and `(not set)` are treated on purpose.** Fault, three rows for one thing. Fix, one label.
- [ ] **F4. Letter case is settled.** Fault, two rows for one page. Fix, `LOWER` where case has no meaning.
- [ ] **F5. The day comes from `event_date`.** Fault, UTC cut. Fix, or convert with the property's zone.
- [ ] **F6. The source field fits the scope.** Fault, the person's first source used for sessions. Fix, the session's field.
- [ ] **F7. Page addresses are cleaned before grouping.** Fault, one page in forty rows by query string. Fix, cut at `?` and `#`.
- [ ] **F8. No contact detail is in the output.** Fault, an email inside an address. Fix, remove, and report it as a tracking fault.

## Orders
- [ ] **O1. Missing and repeated ids are counted first.** Fault, skipped. Fix, the purchase health query.
- [ ] **O2. One row for each id before adding.** Fault, repeats in revenue. Fix, first event for each id.
- [ ] **O3. Empty ids are shown, not dropped.** Fault, sales vanish. Fix, their own line.
- [ ] **O4. Currency is one.** Fault, several added together. Fix, group by it, or use the converted field and say so.
- [ ] **O5. Item totals are compared with order totals.** Fault, far apart. Fix, quantity, shipping or discount.

## Cost
- [ ] **C1. Both ends of the suffix are fixed.** Fault, open. Fix, dates as text.
- [ ] **C2. The bytes were read before the run.** Fault, run first. Fix, the editor's estimate, against the owner's limit.
- [ ] **C3. Columns are named.** Fault, a star. Fix, the ones used.
- [ ] **C4. Dashboards read a summary table.** Fault, raw events on each page load. Fix, a daily table, with a yes.
- [ ] **C5. Scheduled queries have an owner and an end date.** Fault, five run nightly for people who left. Fix, list, ask, pause.

## Result
- [ ] **R1. One day was run and one person followed by hand.** Fault, straight to the year. Fix, ten rows, one id, in time order.
- [ ] **R2. The total equals the sum of its groups, or the reason is known.** Fault, people counted in two groups. Fix, say that groups overlap.
- [ ] **R3. The interface gap has a reason.** Fault, "BigQuery is more accurate". Fix, the table in the skill.
- [ ] **R4. A second route gives the same answer.** Another query or the store's list. Fault, not tried on a money figure. Fix, try.
- [ ] **R5. Very round, zero or perfect figures were doubted.** Fault, 100 percent accepted. Fix, look at the filter.
- [ ] **R6. Column names carry the unit.** Fault, `count`. Fix, `orders`, `sessions`.
- [ ] **R7. The saved query says question, unit, author, date and check.** Fault, `query_7`. Fix, a comment on top.

## By request

| Request | Run first |
|---|---|
| Revenue or orders | O1 to O4, D1, F5 |
| Sessions by channel | G2, G6, F6, D7 |
| Funnel or paths | G1, D6, Q1 |
| Landing pages | F7, G6, F3 |
| Return visits | D3, G3, Q3 |
| A dashboard feed | C4, D2, R7 |
| "It does not match GA4" | Q4, D2, D7, F5, R3 |
