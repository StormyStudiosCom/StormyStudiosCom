# Does the enquiry point to the right property?

Imagine a buyer opening two listings, comparing the photos and enquiring about the first. The website thanks them. The agent receives an email about the second property.

That’s a failure a single-tab form test can miss. It can happen when a site remembers the most recently viewed listing for the whole session. Here’s how to catch it before launch.

For a quick handover with a client, use [the three-question enquiry checklist](https://stormystudios.com/devon-web-design/#two-tab-test). It suggests what to fix first. Answers stay on the page. For a release test, include the delivery and error checks below.

## A two-tab check

Use a staging site with a test inbox. Disable live CRM actions, customer replies and lead reporting for the test. Use made-up details and an address you control.

1. Open listing A. Write down its public reference and URL. Start the enquiry and put `TEST A` in the message.
2. Open listing B in another tab in the **same browser**. Note its reference and URL. Leave both tabs open.
3. Return to A and submit. Open the resulting email, follow its property link and check the reference against your note.
4. Submit `TEST B` in the second tab. Check the second message independently. If you use a test CRM, compare both records with the emails.
5. Repeat in reverse order on a phone. On the first attempt, leave a required field blank, then correct it. Check that only the successful attempt creates a lead.

| Where to check | TEST A | TEST B |
| --- | --- | --- |
| Property shown beside the form | A | B |
| Reference in the agent’s email | A | B |
| Listing opened from the email | A | B |
| New lead in the test CRM, if connected | One for A | One for B |
| Test message in the live sales pipeline | None | None |

## If the references differ

Check the form, then the receiving application, then the email template. The form should identify the listing it belongs to. On submission, resolve that identifier against the property records and construct the public link on the server. Use the same resolved record for the email and any CRM entry.

Try one more case. Withdraw a test property while a visitor still has the form open. Agree with the agent what the visitor should see. If the visitor can still request alternatives, retain the original reference and explain the change in the message.

## Record the result

Copy this into the release notes. Use test references only.

```text
Date and build
Device and browser
Order submitted
Expected references
References received in test inbox and CRM
Outcome after a validation error
Outcome after a withdrawal
Remaining issue and owner
```

On [Ware Commercial’s website](https://stormystudios.com/work/ware-commercial/), a buyer’s enquiry carries the listing link through to the agent. The test above is a general release check. The opening scenario is illustrative.

For the earlier step in the journey, use the [search intent review](../search-intent-review/) to check whether buyers reach listings and owners reach valuation advice.
