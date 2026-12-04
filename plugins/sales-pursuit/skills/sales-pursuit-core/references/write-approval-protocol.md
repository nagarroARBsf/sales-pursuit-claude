# Write approval protocol

Salesforce is a system of record. A wrong value will be trusted by the next person who reads it. Follow these steps for every write.

## Updates to existing records (`updateSobjectRecord`, `updateRelatedRecord`)
1. **Read first.** Query the record's current values for every field you plan to change (one SOQL query). Confirm the rep owns it, or that the rep asked for this record by name.
2. **Check the schema** (`getObjectSchema`, once per object per conversation). Use only API names that exist and are `updateable`. One non-writable field makes Salesforce reject the whole update. Picklist values must match the schema's `picklistValues` exactly.
3. **Drop no-op fields.** If a proposed value equals the current value, leave it out. If nothing is left, say "No change needed" and stop.
4. **Show the change** as a table, using field labels:

   | Field | Current | Proposed |
   |---|---|---|
   | Status | Open | Working |

   Then ask: "Shall I update <record link>?"
5. **Write once** after an explicit yes, with all approved fields in a single call (`body` as an object).
6. **Report only what the tool returned.** Never say a change was saved before the tool result confirms it. On an error, follow the error rules in `salesforce-conventions.md`.

## Creates and deletes (`createSobjectRecord`, `deleteSobjectRecord`, `deleteRelatedRecord`)
- Never without the rep's explicit confirmation. Present the proposed record(s) or the record to delete first, then ask ("Shall I create these 3 leads?").
- For bulk operations, confirm with counts and a short preview, not a row for every record.

## When not to ask again
- The rep's message is itself an explicit command for a specific write on a known record ("log this call on Acme", "set the close date to 30 June"): still show the change table, but you may write in the same turn if nothing in it is a guess.
- The rep already confirmed this exact change earlier in the conversation: execute it now without asking again.
- If the rep declines or changes the request, follow the new instruction.

Claude's own tool-permission prompt may also appear before a write. It is an extra gate and does not replace this protocol.
