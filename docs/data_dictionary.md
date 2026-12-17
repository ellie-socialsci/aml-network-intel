# Data dictionary: transactions.parquet

Source: IBM Transactions for Anti-Money Laundering, HI-Small (Kaggle version), converted by `scripts/01_to_parquet.py`. 5,078,345 rows, one row per transaction.

| Column | Type | Meaning | Example | Notes |
| --- | --- | --- | --- | --- |
| `txn_id` | BIGINT (whole number) | Row ID added during conversion | 1 | Not in the raw file |
| `ts` | TIMESTAMP (date and time) | Time of the transaction | 2022-09-01 00:20 | Minute precision; raw rows are not time-sorted; range 2022-09-01 to 2022-09-18 |
| `from_bank` | VARCHAR (text) | Sending bank code | 010 | Identifier, kept as text to keep leading zeros |
| `from_account` | VARCHAR (text) | Sending account ID | 8000EBD30 | Use with `from_bank` as the account key: 4 account IDs appear under more than one bank |
| `to_bank` | VARCHAR (text) | Receiving bank code | 001 | Same format as `from_bank` |
| `to_account` | VARCHAR (text) | Receiving account ID | 8000F5340 | Use with `to_bank` as the account key |
| `amount_received` | DOUBLE (decimal) | Amount credited to the receiver, in `receiving_currency` | 3697.34 | Differs from `amount_paid` only when the two currencies differ (1.4% of rows) |
| `receiving_currency` | VARCHAR (text) | Currency the receiver got | US Dollar | 15 currencies incl. Bitcoin; no NZ dollar |
| `amount_paid` | DOUBLE (decimal) | Amount debited from the sender, in `payment_currency` | 3697.34 | Ranges from 0.000001 to about 1.05 trillion; extreme values to check |
| `payment_currency` | VARCHAR (text) | Currency the sender paid in | US Dollar | Amounts are not comparable across currencies without conversion |
| `payment_format` | VARCHAR (text) | Payment method | Cheque | 7 values: Cheque, Credit Card, ACH, Cash, Reinvestment, Wire, Bitcoin. Reinvestment rows are always self-transfers |
| `is_laundering` | TINYINT (small whole number) | Ground-truth label: 1 = part of a laundering pattern, 0 = normal | 0 | 5,177 positives (0.10%). Synthetic label; real data has no complete labels |