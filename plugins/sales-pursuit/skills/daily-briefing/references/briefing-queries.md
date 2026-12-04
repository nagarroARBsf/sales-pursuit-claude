# Daily briefing query set

Replace `<UserId>` with the rep's Salesforce User Id and `<UserEmail>` with their email. Run every query in one parallel round with `soqlQuery({"q": "..."})`. Drop the two email queries when the rep's email is unknown (a blank filter would match every message).

Each query feeds one section of the briefing.

## Today's Numbers (aggregates; use the values as returned)
```sql
SELECT SUM(Amount) open_pipeline_amount, COUNT(Id) open_deal_count FROM Opportunity WHERE OwnerId = '<UserId>' AND IsClosed = FALSE
SELECT SUM(Amount) closing_month_amount, COUNT(Id) closing_month_count FROM Opportunity WHERE OwnerId = '<UserId>' AND IsClosed = FALSE AND CloseDate = THIS_MONTH
SELECT COUNT(Id) meetings_today FROM Event WHERE OwnerId = '<UserId>' AND StartDateTime = TODAY
SELECT COUNT(Id) open_tasks FROM Task WHERE OwnerId = '<UserId>' AND Status != 'Completed'
```

## Today's Meetings (today and tomorrow)
`Type` and `ShowAs` are left out on purpose: they are optional Event fields, and selecting one an org hasn't enabled fails the query. Classify customer versus internal meetings from Who and What.
```sql
SELECT Id, Subject, IsAllDayEvent, StartDateTime, EndDateTime, Location, Description, WhoId, Who.Name, WhatId, What.Name FROM Event WHERE OwnerId = '<UserId>' AND StartDateTime >= TODAY AND StartDateTime <= NEXT_N_DAYS:1 ORDER BY StartDateTime ASC LIMIT 20
```

## Pipeline Alerts
```sql
-- Needs attention: overdue close date
SELECT Id, Name, StageName, Amount, Probability, CloseDate, LastActivityDate, NextStep FROM Opportunity WHERE OwnerId = '<UserId>' AND IsClosed = FALSE AND CloseDate < TODAY ORDER BY CloseDate ASC LIMIT 20
-- Needs attention: no activity in 14+ days
SELECT Id, Name, StageName, Amount, Probability, CloseDate, LastActivityDate, NextStep FROM Opportunity WHERE OwnerId = '<UserId>' AND IsClosed = FALSE AND (LastActivityDate < LAST_N_DAYS:14 OR LastActivityDate = null) ORDER BY Amount DESC NULLS LAST LIMIT 20
-- Closing this week
SELECT Id, Name, StageName, Amount, Probability, CloseDate, LastActivityDate, NextStep FROM Opportunity WHERE OwnerId = '<UserId>' AND IsClosed = FALSE AND CloseDate = THIS_WEEK ORDER BY CloseDate ASC LIMIT 20
```

## Email Priorities (only if Salesforce stores email; EmailMessage.Status: '0' New, '1' Read, '2' Replied, '3' Sent)
```sql
-- Needs response
SELECT Id, Subject, FromName, FromAddress, ToAddress, MessageDate, Status, RelatedToId FROM EmailMessage WHERE Incoming = TRUE AND Status IN ('0', '1') AND ToAddress LIKE '%<UserEmail>%' ORDER BY MessageDate DESC LIMIT 20
-- Waiting on reply (sent 2 to 21 days ago; cross-check against the inbound list)
SELECT Id, Subject, FromAddress, ToAddress, MessageDate, Status, RelatedToId FROM EmailMessage WHERE Incoming = FALSE AND FromAddress LIKE '%<UserEmail>%' AND MessageDate < LAST_N_DAYS:2 AND MessageDate >= LAST_N_DAYS:21 ORDER BY MessageDate DESC LIMIT 20
```

## Supporting context (#1 Priority, meeting context, Suggested Actions)
```sql
SELECT Id, Name, Company, Status, Rating, LeadSource, CreatedDate, LastModifiedDate, LastActivityDate FROM Lead WHERE OwnerId = '<UserId>' AND IsConverted = FALSE ORDER BY LastModifiedDate DESC LIMIT 20
SELECT Id, Name, StageName, Amount, CloseDate, Probability, ForecastCategoryName, LastActivityDate, LastModifiedDate, NextStep FROM Opportunity WHERE OwnerId = '<UserId>' AND IsClosed = FALSE ORDER BY CloseDate ASC LIMIT 20
SELECT Id, Subject, Status, Priority, ActivityDate, WhatId, What.Name, WhoId, Who.Name FROM Task WHERE OwnerId = '<UserId>' AND Status != 'Completed' ORDER BY ActivityDate ASC LIMIT 20
SELECT Id, Subject, ActivityDate, Status, WhatId, What.Name FROM Task WHERE OwnerId = '<UserId>' AND Status = 'Completed' ORDER BY ActivityDate DESC LIMIT 10
SELECT Id, CaseNumber, Subject, Status, Priority, Account.Name, CreatedDate FROM Case WHERE OwnerId = '<UserId>' AND IsClosed = FALSE ORDER BY Priority DESC, CreatedDate ASC LIMIT 20
```

Hot leads, high-value deals and overdue tasks come from these rows (Rating = 'Hot', Amount > 50,000, ActivityDate < today), so they need no separate queries.

## Optional (only if the org uses these objects)
```sql
SELECT Id, Name, GrandTotal, Status, ExpirationDate, Opportunity.Name FROM Quote WHERE OwnerId = '<UserId>' ORDER BY LastModifiedDate DESC LIMIT 20
SELECT Id, ContractNumber, Status, StartDate, EndDate, Account.Name FROM Contract WHERE OwnerId = '<UserId>' ORDER BY EndDate ASC LIMIT 20
```
