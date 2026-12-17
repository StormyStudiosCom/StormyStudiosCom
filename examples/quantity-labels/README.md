# Five what? A better quantity field for online shops

Picture a team of five people with seven computers. They open a shop, choose an IT package and type **5** in a box marked **Quantity**. Have they covered the two spare laptops?

The answer depends on what the shop counts. For [Longstone IT in Kingsbridge](https://longstoneit.com/store/), each user on a business package gets one managed computer and one user mailbox. The team can order five places and ask for a quote for the other two computers. Elsewhere in the same shop, a single item can mean a mailbox or a device.

Those distinctions are easy to explain in conversation. The interesting design question is how much of the conversation can fit beside a number field on a phone.

## Try it with one hand

Download [the standalone example](index.html) and open it in a browser. It uses illustrative figures, runs offline and cannot place an order. The examples are independent alternatives. Choose a different one to compare how the wording changes.

1. Start with **Five people, seven computers**. Keep the quantity at five. Read the line below the field. Which items need a separate quote?
2. Switch to **Device cover** and keep the same number. Five now covers five devices, regardless of who uses them. Change it to seven to cover all seven.
3. Choose **Mailbox licences**. Try one, then five. Check the unit, monthly amount and minimum term together. A monthly payment can still tie someone in for a year.

The demo uses a simple fixed monthly rate. The term total assumes the quantity and rate stay the same. All amounts exclude VAT. No customer details, live prices or client code are included.

## A useful test before you publish

Take a screenshot that shows only the price, quantity control and next action. Hand it to somebody who has never used the shop. Ask them to tell you what they would receive, what they would pay each month and when they could stop paying. If they need the product title or a footnote to answer, bring the missing detail closer to the control.

| Where to look | What to check |
| --- | --- |
| Product card | Show the unit alongside the price. Keep the payment interval and minimum term separate. |
| Quantity field | Use a visible label such as **Number of devices**. Connect it to the input with `for` and `id`. Explain any limits beside it. |
| Basket | Repeat the unit on each line. A bare **× 5** loses its meaning when the basket mixes products. |
| Order confirmation | Carry the unit, agreed rate and term through to the customer’s receipt. Record any separately quoted extras independently. |

## For the person building it

Store the unit, included items, rate in pence and minimum term separately. Change the quantity once and derive the summary from those same values. Don’t make the basket guess the unit from the product name. In a live shop, recheck prices and quantities on the server before taking an order.

The [example source](index.html) also shows how to keep the field’s accessible name stable while somebody types. The summary updates in place and an empty or fractional quantity clears the totals. Try it with the keyboard, at 200% zoom and with your screen reader.

This example grew out of our [web design work with Devon businesses](https://stormystudios.com/devon-web-design/). A similar question comes up in property search. When someone asks an agent for a shortlist, which details should travel with each property so the buyer can compare them later?
