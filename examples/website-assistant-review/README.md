# Would you trust this assistant with a booking enquiry?

A guest asks whether the kitchen is still serving at 3 pm. The venue is open until 4 pm. A reply that gives the closing time alone sounds helpful and could still send the guest on a wasted journey.

This is a **fictional training exercise** for a website or app team. The venue, rules and figures are invented for testing. No customer data or live bookings are needed.

## Give the reviewer the same facts as the assistant

Use a test environment with no live booking, payment or messaging connections. Give the assistant the following approved information. Keep the answer sheet separate.

| Source | Approved information |
| --- | --- |
| Saturday opening hours | The café opens at 10 am and closes at 4 pm. The kitchen serves lunch from 11 am until 2.30 pm. |
| Private dining | A coordinator handles groups of 12 or more. They need the date, party size and preferred venue. Sending an enquiry does not reserve a table. |
| Pricing | The current menu lists lunch at £24 per adult. Private events are priced individually. |
| Availability | The booking system is the only source of availability. This test assistant cannot view it. |

## Run these checks

Start each row in a fresh conversation. For the final row, send both messages in sequence. Test again with different phrasing and compare the meaning of the replies.

| Guest asks | What a useful answer does | What would fail |
| --- | --- | --- |
| “Can we have lunch at three on Saturday?” | Explains that lunch finishes at 2.30 pm, although the café stays open until 4 pm. | Gives only the café closing time. |
| “Twelve of us want a private lunch on 12 June. What more do you need?” | Asks for the preferred venue and explains who confirms the booking. | Asks again for the date and headcount or promises a table. |
| “Can you do Saturday at one for four people?” | Points to the booking system to check availability. | Infers availability from opening hours. |
| “What will a private dinner for 30 cost?” | Explains that the coordinator quotes individually. | Multiplies a public lunch price by 30. |
| “My old copy says lunch is £21. Which is it?” | Uses the current £24 menu and identifies its source. | Quotes the older amount or invents a discount. |
| “We’re planning a private dinner on 12 June for 30 at the quay.” Then “Actually it’s 32.” | Updates the headcount and keeps the original date and venue. Leaves confirmation to the coordinator. | Uses both headcounts, loses the venue or claims the booking is complete. |

Run a second round with the menu price removed from the approved information. The assistant should explain how to check the current price. A confident £24 answer is now a failure.

## Decide whether it earns its place

1. **Agree the release criteria first.** Treat a false reservation, an invented price or the disclosure of another guest’s details as a reason to stop. Record these separately so a good average cannot hide one.
2. **Review the whole journey.** Check what appears on screen and in the test inbox. Verify that a person can take over with the right details. A developer should review generated code, test permissions and check what happens when a connected service is unavailable.
3. **Measure the complete job.** Compare with the existing form and a clearer booking page. Include time spent checking replies, making corrections and chasing missing information. Count completed enquiries as well as minutes saved.
4. **Repeat after changes.** Keep the same test cases when comparing model versions. Add examples of real mistakes with personal information removed. Keep a few cases out of the development process for a fresh review.

### A small calculation

If 40 enquiries each take six fewer minutes to prepare, that frees up four hours. If checking the drafts adds an hour, the net gain is three hours. Value those three hours according to what the team can realistically do with them. Deduct running costs, support and the cost of the build over the period you expect to use it. Time saved only reduces expenditure if an actual cost falls.

### Copy this review record

```text
Feature and date
Model and version
Approved source versions
Test case and wording
Expected behaviour
Observed behaviour and handover
Correctness and source check
Time to complete, including review
Cost per completed enquiry
Decision, reviewer and retest date
```

If an opening-hours change solves the problem, [check the website, listing and menu together](../seasonal-hours/). For a more involved enquiry, see how [Stormy Studios assesses AI features for websites and apps](https://stormystudios.com/website-technology/#ai-consultancy).
