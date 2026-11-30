# Entity Relationship Diagram (ERD): UmoyaTrack

![UmoyaTrack ERD](erd.png)

The diagram source is `erd.mmd` (Mermaid). PK = primary key, FK = foreign key, UK = unique key.

## Entities and relationships

| Relationship | Cardinality | Meaning |
|---|---|---|
| customers to waybills | one to many | A customer sends many parcels; a waybill belongs to one customer |
| recipients to waybills | one to one (optional) | Each waybill has its own recipient record, kept separately because it holds personal information |
| drivers to waybills | one to many (optional) | A driver delivers many parcels; a parcel may not yet have a driver |
| zones, services to waybills | one to many | Each waybill has one zone and one service |
| statuses to waybills | one to many | Each waybill has one current status |
| users to waybills | one to many | Each waybill records the user who captured it |
| waybills to status_history | one to many | Every status change is a row; the history is never overwritten |
| statuses to status_history | one to many | Each history row points to the new status (and to the old status, `old_status`, not drawn to keep the diagram readable) |
| users to status_history | one to many (optional) | The user who made the change; empty when the system made it |
| drivers to users | one to one (optional) | A DRIVER user is linked to one driver record |
| users to audit_log | one to many (optional) | Events caused by a user |
| waybill_sequence | none | Stand-alone table that holds the last waybill number used |

## Design decisions

1. **Recipient details are separate** from the waybill, so the personal information can be restricted to need-to-know roles and anonymised after five years without touching billing data (UP-01).
2. **Status history is its own table**, so every change keeps the date, the user and the old and new status (FR-19). The newest status is copied into `waybills.current_status` by a trigger so that status reports and searches stay fast.
3. **Fees are stored as integer cents** to avoid decimal rounding errors, and the band and fee are stored with the waybill as a record of what was charged.
4. **Lookup tables** for zones, services and statuses stop invalid codes entering the data and remove repeated text (third normal form).
5. **The waybill number comes from `waybill_sequence`**, increased inside a transaction, with a UNIQUE constraint on `waybill_number` as the final safeguard (FR-08, NFR-17).
6. **Normalisation:** the model is in third normal form. The details are in the data dictionary.
