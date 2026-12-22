# Did the search lead to the right page?

**Demo data.** All page paths and traffic figures in this example are fictional.

Imagine two people searching in Exeter. A hotel owner wants a valuation. A buyer wants to see hotels for sale. Both might search for a commercial property agent. If you group their visits together, a busy listings page can hide a difficult journey for owners.

This small offline check groups search traffic by the task you assign to each query. It shows which unexpected pages received the most clicks and how much of each task’s traffic they took.

## Run the example

Save `review.py` and `sample.csv` in the same folder. Run this command in that folder with Python 3.8 or later. No packages, network access or account are required.

```sh
python3 review.py sample.csv
```

```text
7 of 28 clicks went to unexpected pages.
Demo — Request a valuation | /hotels-for-sale/ | 6/9 clicks, 46 impressions | expected /sell-a-hotel/
Demo — Find a hotel to buy | /sell-a-hotel/ | 1/19 clicks, 20 impressions | expected /hotels-for-sale/
Demo — Find a hotel to buy | /contact/ | 0/19 clicks, 52 impressions | expected /hotels-for-sale/
```

In the example, the contact page had the most unexpected impressions, yet nobody clicked it. Start with the listings page, where six of the nine valuation clicks landed. Open it on a phone. Can an owner find the valuation route without returning to search?

## Prepare your own CSV

1. Choose a single site, date range, country and device group. Use rows with **query and page together**. In Search Console, filter by one exact query and open **Pages**, then repeat for each query. Separate query and page totals cannot tell you which led to which.
2. Choose the task and expected page before reviewing the traffic. For example, “sell my hotel in Exeter” suggests a valuation. Set aside ambiguous searches such as “hotel agents Exeter” and cases where several destinations are equally suitable.
3. Copy the sample header. Enter one row per query and page pair. Keep the task label and expected path consistent across related queries. Leave the query itself out of the file. Use whole counts without separators.
4. Use paths from one host. Keep case and trailing slashes consistent with your preferred URLs. Remove tracking parameters and fragments. Exclude sites where query strings distinguish different content. The script compares paths exactly.
5. Run `python3 review.py my-review.csv`. Keep real exports private.

Repeated task and page pairs are added together, so avoid overlapping exports. The denominator includes all clicks for the task, including those to the expected page. Rows are ordered by unexpected clicks, then impressions. These totals cover only the rows you supplied.

## Decide what to change

An unexpected destination can still do the job. Check the page title, opening copy and next action before changing anything. If a useful listings page also attracts owners, try a clear link to valuations. Preserve the buyer journey. Compare equivalent periods afterwards and check completed valuation requests alongside clicks.

For two real Devon examples, see [how we separated property enquiries at Ware Commercial and routed IT enquiries at Longstone](https://stormystudios.com/seo-cornwall-devon/#seo-work).

## Check the device mix before you make a change

Repeat the review with the same dates and country, filtering once for phones and once for desktops. If a problem is concentrated on one device, reproduce that journey first. Check the route on a real screen before editing a title or moving a page.

In a separate [two-week comparison from our own UK search results](https://stormystudios.com/seo-cornwall-devon/#cornwall-search-study), mobile clicks for one query rose by eleven while desktop clicks fell by one. That tells us which device to start testing on. It cannot tell us whether ten extra people got in touch. These observations are separate from the fictional property data above.
