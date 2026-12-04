# Salesforce conventions

## Who the rep is
Every query on owned data is scoped to the rep who is signed in to the Salesforce connector.

1. Once per conversation, find the rep's User record. If the connector offers a current-user tool, use it. Otherwise ask the rep for their Salesforce username or email (once) and run:
   `SELECT Id, Name, FirstName, Email, Username, Title FROM User WHERE Username = '<username>' OR Email = '<email>' LIMIT 2`
   If two rows come back, ask which one.
2. Remember the `Id` (CurrentUserId) and `Name` (email sign-off) for the rest of the conversation.
3. If you cannot resolve the rep, say so. Never guess an owner.

## Scoping
- Every query on an owner-based object (Lead, Opportunity, Account, Contact, Case, Task, Event, custom objects) filters `WHERE OwnerId = '<CurrentUserId>'`, joined to other filters with AND.
- At most **20 records** unless the rep asks for more.

## Tool argument shapes
Use exactly these argument names, whatever a tool description implies.
- The query parameter is **`q`** for both `soqlQuery` and `find`:
  - `soqlQuery({"q": "SELECT Id, Name FROM Lead WHERE OwnerId = '005...' LIMIT 20"})`
  - `find({"q": "FIND {Acme} IN NAME FIELDS RETURNING Account(Id, Name)"})`
- `getObjectSchema` takes **`objects`** (plural, comma-separated): `{}` for the object list, `{"objects": "Lead"}` or `{"objects": "Lead,Opportunity"}` for fields. (Some tool descriptions mention `describe_sobject`; the real tool is `getObjectSchema`.)
- **`body` is a JSON object, never a string**, for `createSobjectRecord`, `updateSobjectRecord` and `updateRelatedRecord`:
  - Right: `{"sobject-name": "Lead", "body": {"FirstName": "Amit", "LastName": "Shah", "Company": "Acme"}}`
  - Wrong: `{"sobject-name": "Lead", "body": "{\"FirstName\": \"Amit\"}"}`
- Path parameters are plain strings: `"sobject-name": "Account"`, `"id": "001..."`.

## Queries
- **One query per object with the full field list.** Select every field the task needs at once; never re-query the same records for more fields.
- Pull parents with dot notation (`Account.Name`, `Owner.Name`, `What.Name`, `Who.Name`) and children with subqueries, for example:
  `SELECT Id, Name, (SELECT Id, Name, StageName, Amount, CloseDate FROM Opportunities), (SELECT Id, Subject, ActivityDate, Status FROM Tasks ORDER BY ActivityDate DESC LIMIT 5) FROM Account WHERE OwnerId = '<CurrentUserId>' LIMIT 20`
- No schema call is needed to read Lead, Contact, Account, Opportunity, Task or Event. If a field is rejected as invalid, check `getObjectSchema` once and retry. (Many orgs have no `Type` field on Task; use `TaskSubtype`.)
- String values in **single quotes**: `WHERE Email = 'john@example.com'`, `WHERE Company LIKE '%Acme%'`.
- SOSL search terms in **single curly braces**: `FIND {Acme} ...`. When SOSL returns Ids, follow up with SOQL filtered by OwnerId.
- **Schema first on writes**: before the first create or update on an object in this conversation, call `getObjectSchema` for it (required fields, API names, picklist values, `updateable`).
- Describe an order only by the field you actually sorted on ("most recently updated", not "most recent activity").

## Empty results are a final answer
`{"totalSize": 0, "done": true, "records": []}` is a complete, successful result: the rep has no matching records. Never re-run it, broaden it or drop its filters. "No meetings today" is the answer.

## Errors
- A tool failure: fix the arguments and retry **once**. If it fails again, report it.
- Apex or validation errors (`CANNOT_INSERT_UPDATE_ACTIVATE_ENTITY`, trigger or class exceptions, `System.NullPointerException`): **do not retry.** Say Salesforce rejected the change because of an org-side Apex or validation rule, quote the error (including the class or trigger name), and suggest contacting the Salesforce admin.
- A connection error during a write: re-query the record before retrying, so you don't create a duplicate.

## Record links
Every named Salesforce record is a Markdown link: `[Name](<org base URL>/lightning/r/<ObjectApiName>/<Id>/view)`. Always select `Id`.
- The org base URL is the rep's My Domain (for example `https://acme.my.salesforce.com`). Take it from any absolute URL in a tool result. If none is available, ask the rep once, or show plain names.
- On a line about a meeting (Event), link only the meeting; don't add its related record on the same line.
