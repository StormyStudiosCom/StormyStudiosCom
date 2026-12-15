# Seasonal opening hours checker

A café can be open at three and have stopped serving lunch at half past two. A search result, a website and a menu can all give the same closing time and still leave someone planning the wrong trip.

This small offline checker helps a venue compare a single day across its website, local business listing and printed or downloadable menu. It produces a line of customer-facing copy and a handover checklist.

## Try it

Download `index.html` and open it in a browser with JavaScript enabled. There is no installation, account or internet connection required.

The fictional example is a café near Looe on Boxing Day 2026. Its website agrees with the team. The listing says the café is closed. The PDF shows the previous year and offers lunch an hour too late. Customers get a clearer answer when the two closing times are shown together.

> Saturday, 26 December 2026  
> Open 10:00–16:00. Food served 11:00–14:30.

For a real project, choose **Start blank**. Both **Start blank** and **Load example** replace the current entries, so copy or print any work you want to keep first.

1. Enter the date and the hours confirmed by the team.
2. Look at each source as a customer would. Record the date it covers and the hours it actually shows. Leave missing details blank. Skip sources you do not use.
3. Copy the checklist, correct the affected notices and check the public versions again. If the browser blocks clipboard access, copy the selected text manually.
4. Repeat for the next exception and the day normal service resumes.

## How the comparison works

| Entry | Meaning |
| --- | --- |
| `09:00–17:00` | One continuous period in local time |
| `10:00-13:00, 17:00-21:00` | Two separate shifts |
| `Closed` | A confirmed closure. A closed venue also closes the kitchen. |
| Blank | Unconfirmed information, including a regular timetable with no stated exception date |

The checker normalises equivalent times, sorts shifts and joins touching intervals. It flags overlaps, invalid times and kitchen service that extends outside the venue's opening periods. For overnight service, use `24:00` as the first day's end and `00:00` as the following day's start.

**Matches** means the date and both schedules agree. **Change** identifies conflicting information. **Check** means some detail is missing or needs interpretation. If a listing only supports venue hours, make sure customers can find the kitchen hours on the linked menu.

This is a manual comparison. It never visits a listing, reads a PDF or publishes changes. The file has no tracking, network requests or persistent storage.

For a related design decision, see how we approached [local search for a restaurant in Cornwall](https://stormystudios.com/seo-cornwall-devon/#local-search) by giving the team one place to manage the web and downloadable menus.
